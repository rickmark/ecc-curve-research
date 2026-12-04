
from sympy import isprime, sqrt_mod
from math import isqrt
import random
def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0:return None
    if P==Q: l=3*P[0]*P[0]*pow(2*P[1],-1,p)%p
    else: l=(Q[1]-P[1])*pow(Q[0]-P[0],-1,p)%p
    x=(l*l-P[0]-Q[0])%p; return (x,(l*(P[0]-x)-P[1])%p)
def mul(k,P,p):
    R=None
    while k:
        if k&1:R=add(R,P,p)
        P=add(P,P,p);k>>=1
    return R
def corn(p):
    r=sqrt_mod(-3,p); a,b=p,r; L=isqrt(p)
    while b>L: a,b=b,a%b
    y2=(p-b*b)//3; y=isqrt(y2); assert y*y==y2; return b,y
def cands(p):
    x,y=corn(p); t,s=2*x,2*y
    return [p+1-v for v in [t,-t,(t+3*s)//2,-(t+3*s)//2,(t-3*s)//2,-(t-3*s)//2]]
def order_of(p,b,os_):
    for _ in range(10):
        while True:
            x=random.randrange(p); r=(x**3+b)%p
            if r and pow(r,(p-1)//2,p)==1: break
        P=(x,sqrt_mod(r,p))
        os_=[o for o in os_ if mul(o,P,p) is None]
        if len(os_)==1:return os_[0]
    return os_[0]
p0=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73
print('sanity n ok:',order_of(p0,7,cands(p0))==0x0100000000000000000001B8FA16DFAB9ACA16B6B3)
X0=0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63
X160=0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62
res=[];nprimes=0
for c in range(1,60001,2):
    p=2**160-2**32-c
    if p%3!=1 or not isprime(p): continue
    nprimes+=1
    os_=cands(p)
    if not any(isprime(o) for o in os_): continue
    for b in range(1,31):
        o=order_of(p,b,os_)
        if isprime(o):
            res.append((c,b,p%7==1,pow((X0**3+b)%p,(p-1)//2,p)==1,pow((X160**3+b)%p,(p-1)//2,p)==1))
print('primes 1 mod 3 scanned:',nprimes,' prime-order pairs:',len(res))
for r in res: print(r)
