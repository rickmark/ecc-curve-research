cd /home/claude && cat > off.py <<'EOF'
from sympy import isprime, sqrt_mod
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
# The half point H = (n+1)/2 * G, so 2H = G. The "shared value" V is x(H). 
# Hypothesis: there is one integer V, and each curve's H is the point with the smallest x >= V-ish on the curve.
# Test: for each curve, is x(H) the SMALLEST x >= (common core) such that a point exists? i.e. count valid x in [core, x(H)).
core=0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c6  # 162-bit shared, last nibble dropped
for k,(p,b,gx,gy,n) in C.items():
    H=mul((n+1)//2,(gx,gy),p); V=H[0]
    base=V&~0xf
    # which low nibble values j give a point, and where does the chosen one rank
    valid=[j for j in range(16) if pow(((base+j)**3+b)%p,(p-1)//2,p)==1]
    used=V&0xf
    # also check: is H's y even or odd / which sqrt chosen
    yv=H[1]; r=(V**3+b)%p; s=sqrt_mod(r,p)
    chose='smaller' if min(s,p-s)==yv else 'larger'
    print(f'{k}: V bits {V.bit_length()} base+{used}, valid nibbles {valid}, rank of used {valid.index(used) if used in valid else "N/A"}, y={chose} (even={yv%2==0})')
    # distance from the 162-bit shared core (scaled into this field width)
    print(f'     V - core_shifted: top hex of V = {hex(V>>152)}')
# Now: counter model. Start from a fixed 156-bit S. For each curve embed S then find smallest t>=0 with S+t on curve.
print('\nCounter model: smallest increment t making (S+t) a valid x, per curve')
for width in (152,156,160):
    S=core>>(162-width) if width<162 else core<<(width-162)
    print(' S width',width, hex(S))
    for k,(p,b,gx,gy,n) in C.items():
        H=mul((n+1)//2,(gx,gy),p); V=H[0]
        # align S into the field: place S in the high bits matching V
        Sx = S << (V.bit_length()-width) if V.bit_length()>width else S>>(width-V.bit_length())
        t=0
        while t< 1<<20:
            x=(Sx+t)
            if x<p and pow((x**3+b)%p,(p-1)//2,p)==1:
                break
            t+=1
        print(f'    {k}: smallest t={t}, matches V? {Sx+t==V}')
EOF
timeout 120 python3 off.py