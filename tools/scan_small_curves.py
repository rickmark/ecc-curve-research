#!/usr/bin/env python3
"""
Scan for 'unusually small' point coordinates (close to 0 or p, in the signed
sense min(v, p-v)) along a generator's orbit, across the NIST prime curves
P-192 / P-224 / P-256 and the Koblitz curve secp256k1, in one or both
directions, so the families can be compared side by side.

Directions:
  inv  (inverse):  G/k = [k^-1 mod n]*G   for k = 1,2,3,...   (primary)
  fwd  (forward):  k*G                    for k = 1,2,3,...

The inverse direction is the one the generator-provenance question needs: it
asks whether G is a small, round multiple *of* some structured point H
(G = k*H, i.e. H = G/k for small k). The forward direction asks whether a small
multiple of G lands on a structured point. G/k is the default.

Curves (all verifiably-random NIST r1 curves except the last):
  p192  P-192 / secp192r1  -- a = -3, verifiably random
  p224  P-224 / secp224r1  -- a = -3, verifiably random
  p256  P-256 / secp256r1  -- a = -3, verifiably random (TLS, web PKI, FIDO2)
  k1    secp256k1          -- Koblitz, a = 0, b = 7      (Bitcoin, Ethereum)

Each field prime is written arithmetically (not as a bare hex literal). At
startup every curve's (p, a, b, Gx, Gy) is checked against the curve equation
y^2 == x^3 + a*x + b (mod p); a failure aborts before any scan.

Prints each new record (a coordinate closer to 0/p than any k before it) per
(curve, direction) section.

Usage:
  python3 scan_small_curves.py [--curve p192|p224|p256|k1|all]
                               [--direction inv|fwd|both]
                               [--seconds N] [--max K] [--target-bits B]
"""
import argparse, time

# Field primes as arithmetic formulas (p192/p224/p256 are the Solinas/NIST
# generalized-Mersenne forms; k1 is the secp256k1 prime). a for the three r1
# curves is -3 mod p, filled in below.
CURVES = {
    "p192": dict(
        p=2**192 - 2**64 - 1,
        a=None,  # (-3) % p
        b=0x64210519E59C80E70FA7E9AB72243049FEB8DEECC146B9B1,
        n=0xFFFFFFFFFFFFFFFFFFFFFFFF99DEF836146BC9B1B4D22831,
        Gx=0x188DA80EB03090F67CBF20EB43A18800F4FF0AFD82FF1012,
        Gy=0x07192B95FFC8DA78631011ED6B24CDD573F977A11E794811,
        label="P-192 / secp192r1 (a = -3, verifiably random)",
    ),
    "p224": dict(
        p=2**224 - 2**96 + 1,
        a=None,  # (-3) % p
        b=0xB4050A850C04B3ABF54132565044B0B7D7BFD8BA270B39432355FFB4,
        n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFF16A2E0B8F03E13DD29455C5C2A3D,
        Gx=0xB70E0CBD6BB4BF7F321390B94A03C1D356C21122343280D6115C1D21,
        Gy=0xBD376388B5F723FB4C22DFE6CD4375A05A07476444D5819985007E34,
        label="P-224 / secp224r1 (a = -3, verifiably random)",
    ),
    "p256": dict(
        p=2**256 - 2**224 + 2**192 + 2**96 - 1,
        a=None,  # (-3) % p
        b=0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B,
        n=0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551,
        Gx=0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
        Gy=0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5,
        label="P-256 / secp256r1 (a = -3, verifiably random)",
    ),
    "k1": dict(
        p=2**256 - 2**32 - 977,
        a=0,
        b=7,
        n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141,
        Gx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
        Gy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
        label="secp256k1 (Koblitz, a = 0, b = 7)",
    ),
}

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
    """y^2 == x^3 + a*x + b (mod p) for the generator G."""
    p, a, b = cur["p"], cur["a"], cur["b"]
    x, y = cur["Gx"], cur["Gy"]
    return (y * y - (x * x * x + a * x + b)) % p == 0

def self_check(names):
    """Abort before scanning if any curve's params are inconsistent."""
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

def scan_one(name, cur, direction, seconds, max_k, target_bits):
    p, a, n = cur["p"], cur["a"], cur["n"]
    G = (cur["Gx"], cur["Gy"])
    expr = "G/k = [k^-1 mod n]*G" if direction == "inv" else "k*G"
    print(f"\n=== {name} {direction} : {expr} ===")
    print(f"{'k':>12} {'coord':>5} {'bits-from-0/p':>13}")
    k = 1; best = p.bit_length() + 1; t0 = time.time()
    P = G  # forward running point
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

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--curve", choices=["p192", "p224", "p256", "k1", "all"], default="all")
    ap.add_argument("--direction", choices=["inv", "fwd", "both"], default="inv")
    ap.add_argument("--seconds", type=float, default=None)
    ap.add_argument("--max", type=int, default=None, dest="max_k")
    ap.add_argument("--target-bits", type=int, default=None)
    args = ap.parse_args()
    if not any([args.seconds, args.max_k, args.target_bits]):
        args.seconds = 10  # per (curve, direction) section
    for nm in ("p192", "p224", "p256"):
        CURVES[nm]["a"] = (-3) % CURVES[nm]["p"]
    names = ["p192", "p224", "p256", "k1"] if args.curve == "all" else [args.curve]
    self_check(names)
    dirs = ["inv", "fwd"] if args.direction == "both" else [args.direction]
    for name in names:
        for d in dirs:
            scan_one(name, CURVES[name], d, args.seconds, args.max_k, args.target_bits)
