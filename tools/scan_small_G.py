#!/usr/bin/env python3
"""
Walk k*G for k = 1,2,3,... on NIST P-256 and search for points whose
coordinates are 'unusually small' -- i.e. close to 0 or to p (small in the
signed sense min(v, p-v)). Prints each new record as the minimum drops, so it
runs until something unusually small shows up (and keeps beating its own record).

Each step is a single point addition (P += G), so the loop is O(1) per k.
Usage: python3 scan_small_G.py [--seconds N] [--max K] [--target-bits B]
"""
import argparse, time

p  = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
a  = (-3) % p
n  = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
Gx = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
Gy = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5

def inv(x): return pow(x, -1, p)

def padd(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q:
        l = (3 * x1 * x1 + a) * inv(2 * y1) % p
    else:
        l = (y2 - y1) * inv(x2 - x1) % p
    x3 = (l * l - x1 - x2) % p
    y3 = (l * (x1 - x3) - y1) % p
    return (x3, y3)

def signed_small(v):
    """How close v is to 0 or p, as a bit-length. Small => structured."""
    return min(v, p - v).bit_length()

def scan(seconds=None, max_k=None, target_bits=None):
    G = (Gx, Gy)
    P = G
    k = 1
    best = 257
    t0 = time.time()
    print(f"scanning P-256 k*G; a record is a coordinate closer to 0/p than any k before it")
    print(f"{'k':>12} {'coord':>5} {'bits-from-0/p':>13}")
    while True:
        x, y = P
        m = min(signed_small(x), signed_small(y))
        if m < best:
            best = m
            which = 'x' if signed_small(x) <= signed_small(y) else 'y'
            val = x if which == 'x' else y
            print(f"{k:>12} {which:>5} {m:>13}   {min(val,p-val):#x}")
            if target_bits is not None and m <= target_bits:
                print(f"\n>>> hit target: coordinate within {target_bits} bits of 0/p at k={k}")
                return k, P
        k += 1
        P = padd(P, G)
        if max_k and k > max_k:
            print(f"\nstopped at max_k={max_k}; best record so far {best} bits from 0/p"); return None
        if seconds and (time.time() - t0) > seconds:
            print(f"\nstopped after {seconds}s at k={k:,}; best record {best} bits from 0/p"); return None

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=None)
    ap.add_argument("--max", type=int, default=None, dest="max_k")
    ap.add_argument("--target-bits", type=int, default=None)
    args = ap.parse_args()
    if not any([args.seconds, args.max_k, args.target_bits]):
        args.seconds = 20
    scan(args.seconds, args.max_k, args.target_bits)
