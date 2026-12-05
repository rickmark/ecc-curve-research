#!/usr/bin/env python3
"""
Scan G/k = [k^-1 mod n] * G on NIST P-256 for k = 1,2,3,... , searching for
points whose coordinates are 'unusually small' -- close to 0 or p in the
signed sense min(v, p-v). Prints each new record as the minimum drops.
Usage: python3 scan_small_Gdivk.py [--seconds N] [--max K] [--target-bits B]
"""
import argparse, time
p  = 2**256 - 2**224 + 2**192 + 2**96 - 1
a  = (-3) % p
n  = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
Gx = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
Gy = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
def inv(x,m): return pow(x,-1,m)
def padd(P,Q):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P; x2,y2=Q
    if x1==x2 and (y1+y2)%p==0: return None
    l=((3*x1*x1+a)*inv(2*y1,p) if P==Q else (y2-y1)*inv(x2-x1,p))%p
    x3=(l*l-x1-x2)%p; y3=(l*(x1-x3)-y1)%p
    return (x3,y3)
def mul(k,P):
    k%=n; R=None
    while k:
        if k&1: R=padd(R,P)
        P=padd(P,P); k>>=1
    return R
def signed_small(v): return min(v,p-v).bit_length()
def scan(seconds=None,max_k=None,target_bits=None):
    G=(Gx,Gy); k=1; best=257; t0=time.time()
    print("scanning P-256 G/k = [k^-1 mod n]*G; record = coordinate closer to 0/p than any k before")
    print(f"{'k':>12} {'coord':>5} {'bits-from-0/p':>13}")
    while True:
        P=mul(inv(k,n),G)
        if P is not None:
            x,y=P; m=min(signed_small(x),signed_small(y))
            if m<best:
                best=m
                which='x' if signed_small(x)<=signed_small(y) else 'y'
                val=x if which=='x' else y
                print(f"{k:>12} {which:>5} {m:>13}   {min(val,p-val):#x}")
                if target_bits is not None and m<=target_bits:
                    print(f"\n>>> hit target within {target_bits} bits of 0/p at k={k}"); return k,P
        k+=1
        if max_k and k>max_k:
            print(f"\nstopped at max_k={max_k}; best {best} bits from 0/p"); return None
        if seconds and (time.time()-t0)>seconds:
            print(f"\nstopped after {seconds}s at k={k:,}; best {best} bits from 0/p"); return None
if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--seconds",type=float,default=None)
    ap.add_argument("--max",type=int,default=None,dest="max_k")
    ap.add_argument("--target-bits",type=int,default=None)
    args=ap.parse_args()
    if not any([args.seconds,args.max_k,args.target_bits]): args.seconds=20
    scan(args.seconds,args.max_k,args.target_bits)
