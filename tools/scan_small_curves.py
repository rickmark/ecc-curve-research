#!/usr/bin/env python3
"""
Scan for 'unusually small' point coordinates (close to 0 or p, in the signed
sense min(v, p-v)) along a generator's orbit, and probe specific scalars
f(n, k) = x(G/k) across the SEC prime Koblitz curves and the NIST r1 curves,
so the families can be compared side by side.

Two modes:

  scan (default)      For k = 1,2,3,..., watch G/k = [k^-1 mod n]*G (inverse,
                      the provenance direction) or k*G (forward) for a point
                      whose x- or y-coordinate is unusually small, and print
                      each new record. --direction picks the direction.

  --scalar-probe      Skip the walk and instead evaluate the specific scalars
                      f(n, k) = x([k^-1 mod n]*G) for k in {2, b, b^-1} plus
                      x(b*G), print each coordinate, and (over the selected
                      Koblitz curves) report the longest common hex substring
                      of their x(G/2) values. This is the half-generator /
                      "shared constant" check the papers census: x(G/2) embeds
                      the same ~148-bit constant across the whole k-family,
                      independent of the field prime or the group order.

Curves (prime-field Koblitz "k" family: a = 0, small-prime b; NIST "r1"
family: a = -3, verifiably random):

  k160  secp160k1   a = 0, b = 7      Koblitz
  k192  secp192k1   a = 0, b = 3      Koblitz
  k224  secp224k1   a = 0, b = 5      Koblitz
  k256  secp256k1   a = 0, b = 7      Koblitz (Bitcoin, Ethereum); alias: k1
  p192  secp192r1   a = -3            verifiably random (NIST P-192)
  p224  secp224r1   a = -3            verifiably random (NIST P-224)
  p256  secp256r1   a = -3            verifiably random (NIST P-256; TLS, FIDO2)

Each field prime is written arithmetically where it has a clean generalized-
Mersenne form; the SEC Koblitz primes are given as literals. At startup every
selected curve's (p, a, b, Gx, Gy) is checked against y^2 == x^3 + a*x + b
(mod p); a failure aborts before any scan or probe.

Usage:
  python3 scan_small_curves.py [--curve KEY|kfamily|rfamily|all]
                               [--direction inv|fwd|both]
                               [--scalar-probe]
                               [--seconds N] [--max K] [--target-bits B]
"""
import argparse, time

CURVES = {
    # --- prime-field Koblitz family: a = 0, small-prime b ---
    "k160": dict(
        p=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73, a=0, b=7,
        n=0x0100000000000000000001B8FA16DFAB9ACA16B6B3,
        Gx=0x3B4C382CE37AA192A4019E763036F4F5DD4D7EBB,
        Gy=0x938CF935318FDCED6BC28286531733C3F03C4FEE,
        label="secp160k1 (Koblitz, a = 0, b = 7)", family="k"),
    "k192": dict(
        p=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37, a=0, b=3,
        n=0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D,
        Gx=0xDB4FF10EC057E9AE26B07D0280B7F4341DA5D1B1EAE06C7D,
        Gy=0x9B2F2F6D9C5628A7844163D015BE86344082AA88D95E2F9D,
        label="secp192k1 (Koblitz, a = 0, b = 3)", family="k"),
    "k224": dict(
        p=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D, a=0, b=5,
        n=0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7,
        Gx=0xA1455B334DF099DF30FC28A169A467E9E47075A90F7E650EB6B7A45C,
        Gy=0x7E089FED7FBA344282CAFBD6F7E319F7C0B0BD59E2CA4BDB556D61A5,
        label="secp224k1 (Koblitz, a = 0, b = 5)", family="k"),
    "k256": dict(
        p=2**256 - 2**32 - 977, a=0, b=7,
        n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141,
        Gx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
        Gy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
        label="secp256k1 (Koblitz, a = 0, b = 7)", family="k"),
    # --- NIST verifiably-random "r1" family: a = -3 ---
    "p192": dict(
        p=2**192 - 2**64 - 1, a=None,
        b=0x64210519E59C80E70FA7E9AB72243049FEB8DEECC146B9B1,
        n=0xFFFFFFFFFFFFFFFFFFFFFFFF99DEF836146BC9B1B4D22831,
        Gx=0x188DA80EB03090F67CBF20EB43A18800F4FF0AFD82FF1012,
        Gy=0x07192B95FFC8DA78631011ED6B24CDD573F977A11E794811,
        label="P-192 / secp192r1 (a = -3, verifiably random)", family="r"),
    "p224": dict(
        p=2**224 - 2**96 + 1, a=None,
        b=0xB4050A850C04B3ABF54132565044B0B7D7BFD8BA270B39432355FFB4,
        n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFF16A2E0B8F03E13DD29455C5C2A3D,
        Gx=0xB70E0CBD6BB4BF7F321390B94A03C1D356C21122343280D6115C1D21,
        Gy=0xBD376388B5F723FB4C22DFE6CD4375A05A07476444D5819985007E34,
        label="P-224 / secp224r1 (a = -3, verifiably random)", family="r"),
    "p256": dict(
        p=2**256 - 2**224 + 2**192 + 2**96 - 1, a=None,
        b=0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B,
        n=0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551,
        Gx=0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
        Gy=0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5,
        label="P-256 / secp256r1 (a = -3, verifiably random)", family="r"),
}
ALIASES = {"k1": "k256"}
ORDER = ["k160", "k192", "k224", "k256", "p192", "p224", "p256"]

def inv(x, m): return pow(x, -1, m)

def padd(P, Q, p, a):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q:
        l = (3 * x1 * x1 + a) * inv(2 * y1, p) % p
    else:
        l = (y2 - y1) * inv(x2 - x1, p) % p
    x3 = (l * l - x1 - x2) % p
    y3 = (l * (x1 - x3) - y1) % p
    return (x3, y3)

def mul(k, P, p, a, n):
    k %= n; R = None; Q = P
    while k:
        if k & 1: R = padd(R, Q, p, a)
        Q = padd(Q, Q, p, a); k >>= 1
    return R

def on_curve(cur):
    p, a, b = cur["p"], cur["a"], cur["b"]
    x, y = cur["Gx"], cur["Gy"]
    return (y * y - (x * x * x + a * x + b)) % p == 0

def self_check(names):
    print("self-check: generator on curve y^2 == x^3 + a*x + b (mod p)")
    ok = True
    for name in names:
        cur = CURVES[name]
        passed = on_curve(cur)
        print(f"  {name:>5}  {'PASS' if passed else 'FAIL'}  {cur['label']}")
        ok = ok and passed
    if not ok:
        raise SystemExit("ABORT: a curve failed the on-curve self-check; "
                         "not scanning. Check the constants, do not guess.")
    print()

def signed_small(v, p): return min(v, p - v).bit_length()

def longest_common_substring(strings):
    if not strings: return ""
    shortest = min(strings, key=len)
    best = ""
    for i in range(len(shortest)):
        for j in range(len(shortest), i + len(best), -1):
            cand = shortest[i:j]
            if all(cand in s for s in strings):
                if len(cand) > len(best): best = cand
                break
    return best

def scalar_probe(names):
    """f(n,k) = x([k^-1 mod n]*G) for k in {2, b, b^-1}, plus x(b*G)."""
    print("scalar probe: f(n,k) = x(G/k) = x([k^-1 mod n]*G), plus x(b*G)\n")
    halves = {}
    for name in names:
        c = CURVES[name]
        p, a, n, b = c["p"], c["a"], c["n"], c["b"]
        G = (c["Gx"], c["Gy"])
        g2 = mul(inv(2, n), G, p, a, n)
        gb = mul(inv(b, n), G, p, a, n)
        bg = mul(b % n, G, p, a, n)
        halves[name] = g2[0]
        bshow = b if b < 1 << 16 else "hash"
        print(f"{name}  ({c['label']}; b = {bshow})")
        for lbl, pt in (("x(G/2)", g2), ("x(G/b)", gb), ("x(b*G)", bg)):
            x = pt[0]
            print(f"    {lbl:>7} = {x:#x}   ({signed_small(x, p)} bits from 0/p)")
        print()
    kfam = [nm for nm in names if CURVES[nm]["family"] == "k"]
    if len(kfam) >= 2:
        hexes = [f"{halves[nm]:x}" for nm in kfam]
        lcs = longest_common_substring(hexes)
        print(f"shared x(G/2) substring across {', '.join(kfam)}:")
        print(f"    '{lcs}'  ({len(lcs)} hex digits ~ {len(lcs)*4} bits)")
        print("    (a fixed constant embedded in x(G/2) on every k-curve, "
              "independent of p and n -- the half-generator 'shared constant')")

def show_constant(names):
    """Decompose x(G/2) = A*2^(4*bhi) + B*2^(4*clen) + C with the split found
    on hex-digit (nibble) boundaries: C is the contiguous low nibbles that
    differ across the Koblitz curves, B is the contiguous run of nibbles above
    them that is identical on every curve, and A is the per-curve high framing.
    On the SEC prime Koblitz curves B is a 152-bit constant (38 hex digits)."""
    kfam = [nm for nm in names if CURVES[nm]["family"] == "k"]
    if len(kfam) < 2:
        print("--show-constant needs >=2 Koblitz curves (try --curve kfamily)"); return
    xs = {}
    for nm in kfam:
        c = CURVES[nm]
        H = mul(inv(2, c["n"]), (c["Gx"], c["Gy"]), c["p"], c["a"], c["n"])
        xs[nm] = H[0]
    hexes = {nm: f"{x:x}" for nm, x in xs.items()}
    L = max(len(h) for h in hexes.values())
    pad = {nm: h.rjust(L, "0") for nm, h in hexes.items()}
    # classify each hex column from the right: equal across all curves?
    eq = [len({pad[nm][L - 1 - i] for nm in kfam}) == 1 for i in range(L)]
    i = 0
    while i < L and not eq[i]:
        i += 1
    clen = i                      # low differing nibbles -> C
    while i < L and eq[i]:
        i += 1
    bhi = i                       # B occupies nibbles [clen, bhi)
    Bw = bhi - clen
    B = (xs[kfam[0]] >> (4 * clen)) & ((1 << (4 * Bw)) - 1)
    print("aligned by low bits (shared run in the middle):")
    for nm in kfam:
        print(f"  {nm:>5}  {pad[nm]}")
    print(f"\nx(G/2) = A*2^{4*bhi} + B*2^{4*clen} + C")
    print(f"B = {B:#x}  ({B.bit_length()} bits, {Bw} hex digits), identical across "
          f"{', '.join(kfam)}\n")
    print(f"{'curve':>6} {'A (high)':>16} {'C (low)':>8}  reconstruct")
    allok = True; Bset = set()
    for nm in kfam:
        x = xs[nm]
        C = x & ((1 << (4 * clen)) - 1)
        Bi = (x >> (4 * clen)) & ((1 << (4 * Bw)) - 1)
        A = x >> (4 * bhi)
        Bset.add(Bi)
        recon = A * (1 << (4 * bhi)) + Bi * (1 << (4 * clen)) + C
        ok = recon == x
        allok = allok and ok
        print(f"{nm:>6} {A:>#16x} {C:>#8x}  {'OK' if ok else 'MISMATCH'}")
    print(f"\nall reconstructions exact: {allok}; B identical: {len(Bset) == 1}")
    print("B is a single constant planted across four different fields and group "
          "orders;\nA (high framing) and C (low nibble) are the per-curve "
          "adjustments the field\nwidth and the curve equation force around it. "
          "A chosen generator, not a break.")

def scan_one(name, cur, direction, seconds, max_k, target_bits):
    p, a, n = cur["p"], cur["a"], cur["n"]
    G = (cur["Gx"], cur["Gy"])
    expr = "G/k = [k^-1 mod n]*G" if direction == "inv" else "k*G"
    print(f"\n=== {name} {direction} : {expr} ===")
    print(f"{'k':>12} {'coord':>5} {'bits-from-0/p':>13}")
    k = 1; best = p.bit_length() + 1; t0 = time.time()
    P = G
    while True:
        pt = mul(inv(k, n), G, p, a, n) if direction == "inv" else P
        if pt is not None:
            x, y = pt
            m = min(signed_small(x, p), signed_small(y, p))
            if m < best:
                best = m
                which = 'x' if signed_small(x, p) <= signed_small(y, p) else 'y'
                val = x if which == 'x' else y
                print(f"{k:>12} {which:>5} {m:>13}   {min(val, p - val):#x}")
                if target_bits is not None and m <= target_bits:
                    print(f">>> {name} {direction}: hit within {target_bits} bits of 0/p at k={k}")
                    return
        k += 1
        if direction == "fwd":
            P = padd(P, G, p, a)
        if max_k and k > max_k:
            print(f"stopped at max_k={max_k}; best {best} bits from 0/p"); return
        if seconds and (time.time() - t0) > seconds:
            print(f"stopped after {seconds}s at k={k:,}; best {best} bits from 0/p"); return

def resolve(curve_arg):
    if curve_arg == "all": return list(ORDER)
    if curve_arg == "kfamily": return [n for n in ORDER if CURVES[n]["family"] == "k"]
    if curve_arg == "rfamily": return [n for n in ORDER if CURVES[n]["family"] == "r"]
    key = ALIASES.get(curve_arg, curve_arg)
    return [key]

if __name__ == "__main__":
    choices = list(ORDER) + list(ALIASES) + ["kfamily", "rfamily", "all"]
    ap = argparse.ArgumentParser()
    ap.add_argument("--curve", choices=choices, default="all")
    ap.add_argument("--direction", choices=["inv", "fwd", "both"], default="inv")
    ap.add_argument("--scalar-probe", action="store_true",
                    help="evaluate f(n,k)=x(G/k) for k in {2,b,b^-1} instead of walking")
    ap.add_argument("--show-constant", action="store_true",
                    help="decompose x(G/2) into A*2^(s+w)+B*2^s+C and show B is identical across the Koblitz curves")
    ap.add_argument("--seconds", type=float, default=None)
    ap.add_argument("--max", type=int, default=None, dest="max_k")
    ap.add_argument("--target-bits", type=int, default=None)
    args = ap.parse_args()
    if not any([args.seconds, args.max_k, args.target_bits]):
        args.seconds = 10
    for nm in ("p192", "p224", "p256"):
        CURVES[nm]["a"] = (-3) % CURVES[nm]["p"]
    names = resolve(args.curve)
    self_check(names)
    if args.show_constant:
        show_constant(names)
    elif args.scalar_probe:
        scalar_probe(names)
    else:
        dirs = ["inv", "fwd"] if args.direction == "both" else [args.direction]
        for name in names:
            for d in dirs:
                scan_one(name, CURVES[name], d, args.seconds, args.max_k, args.target_bits)
