cd /home/claude && cat > rel.py <<'EOF'
from sympy import n_order, isprime, sqrt_mod
from math import gcd
core=0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6
F=[2,3,7,43,13217,147227,10701583,1003369105457,83266702588577]
prod=1
for q in F: prod*=q
print('factorisation complete:',prod==core)
C={'160':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,7,0x3B4C382CE37AA192A4019E763036F4F5DD4D7EBB,0x938CF935318FDCED6BC28286531733C3F03C4FEE,0x0100000000000000000001B8FA16DFAB9ACA16B6B3),
'192':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,3,0xDB4FF10EC057E9AE26B07D0280B7F4341DA5D1B1EAE06C7D,0x9B2F2F6D9C5628A7844163D015BE86344082AA88D95E2F9D,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D),
'224':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,5,0xA1455B334DF099DF30FC28A169A467E9E47075A90F7E650EB6B7A45C,0x7E089FED7FBA344282CAFBD6F7E319F7C0B0BD59E2CA4BDB556D61A5,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7),
'256':(2**256-2**32-977,7,0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141)}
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
print('\nA. order of 2 and of each field prime modulo the odd prime factors of the core (small order = structure)')
for q in F[1:]:
    row=[f'ord2={n_order(2,q)}']
    for k,(p,*_) in C.items(): row.append(f'ord p{k}={n_order(p%q,q)}')
    print(f'  q={q} (q-1={q-1}, q%7={q%7}, q%3={q%3}):',' '.join(row))
print('\nB. 1806-divisibility of real curve values (each has 1-in-1806 chance); also mod 43')
looks=0;hits=[]
for k,(p,b,gx,gy,n) in C.items():
    t=p+1-n; H=mul((n+1)//2,(gx,gy),p)
    vals={'p':p,'p-1':p-1,'n':n,'n-1':n-1,'n+1':n+1,'t':t,'Gx':gx,'Gy':gy,'Hx':H[0],'Hy':H[1],'p-Hy':p-H[1]}
    print(' ',k,{a:(v%43) for a,v in vals.items()})
    for a,v in vals.items():
        looks+=1
        if v%1806==0: hits.append((k,a))
        if a not in('p-1',) and v%43==0: hits.append((k,a,'43'))
print('  looks:',looks,' hits:',hits)
print('\nC. is the short x special to G/2?  bit lengths of x(G/k)')
for k,(p,b,gx,gy,n) in C.items():
    print(' ',k,{d:mul(pow(d,-1,n),(gx,gy),p)[0].bit_length() for d in (2,3,4,5,6,7,8)}, 'field bits',p.bit_length())
print('\nD. gcd(core, curve quantities) beyond 42')
for k,(p,b,gx,gy,n) in C.items():
    t=p+1-n
    print(' ',k,'gcd(core,p-1)=',gcd(core,p-1),' gcd(core,p+1)=',gcd(core,p+1),' gcd(core,n-1)=',gcd(core,n-1),' gcd(core,n+1)=',gcd(core,n+1),' gcd(core,t)=',gcd(core,t))
EOF
timeout 250 python3 rel.py