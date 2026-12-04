cd /home/claude && cat > syl.py <<'EOF'
from sympy import isprime, sqrt_mod
from math import isqrt
import random, collections
C={'secp160k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,0x0100000000000000000001B8FA16DFAB9ACA16B6B3,7),
'secp192k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D,3),
'secp224k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7,5),
'secp256k1':(2**256-2**32-977,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141,7)}
print('Sylvester moduli: 2,3,7,43,1807(=13*139)')
for nm,(p,n,b) in C.items():
    print(nm,'p%43',p%43,'p%13',p%13,'p%139',p%139,'| p%4',p%4,'| n%43',n%43,'(n-1)%43',(n-1)%43,'(n-1)%2,3,7:',(n-1)%2,(n-1)%3,(n-1)%7)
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
    y2=(p-b*b)//3; y=isqrt(y2); return b,y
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
# empirical: residue of p mod 7 among primes where b gives prime order
dist={3:collections.Counter(),5:collections.Counter(),7:collections.Counter()}
dist34={7:collections.Counter()}
for c in range(1,1500001,2):
    p=2**160-2**32-c
    if p%3!=1 or not isprime(p): continue
    os_=cands(p)
    if not any(isprime(o) for o in os_): continue
    for b in (3,5,7):
        if isprime(order_of(p,b,os_)):
            dist[b][p%7]+=1
            if b==7 and p%4==3: dist34[7][p%7]+=1
for b in dist: print('b=',b,'p mod 7 counts',dict(sorted(dist[b].items())),'total',sum(dist[b].values()))
print('b=7, p=3 mod 4:',dict(sorted(dist34[7].items())))
EOF
timeout 280 python3 syl.py