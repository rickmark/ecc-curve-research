
from sympy import isprime, sqrt_mod
from sympy.solvers.diophantine.diophantine import cornacchia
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
def order_of(p,b):
    t,s=list(cornacchia(1,3,4*p))[0]
    os_=[p+1-x for x in [t,-t,(t+3*s)//2,-(t+3*s)//2,(t-3*s)//2,-(t-3*s)//2]]
    for _ in range(6):
        while True:
            x=random.randrange(p); r=(x**3+b)%p
            if pow(r,(p-1)//2,p)==1: break
        P=(x,sqrt_mod(r,p))
        os_=[o for o in os_ if mul(o,P,p) is None]
        if len(os_)==1:return os_[0]
    return os_[0]
X0=0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63
p0=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73
print('used c =',2**160-2**32-p0)
n=0;c=1
while n<8:
    p=2**160-2**32-c
    if isprime(p) and p%7==1:
        row=[(b,isprime(order_of(p,b)),pow((X0**3+b)%p,(p-1)//2,p)==1) for b in (3,5,7)]
        print(c,row,'<-- used' if p==p0 else ''); n+=1
    c+=2
