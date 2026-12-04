cd /home/claude && cat > e7.py <<'EOF'
from sympy import isprime, primerange
C={'secp160k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,0x0100000000000000000001B8FA16DFAB9ACA16B6B3),
'secp192k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D),
'secp224k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7),
'secp256k1':(2**256-2**32-977,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141)}
P=list(primerange(2,2*10**6))
for nm,(p,n) in C.items():
    t=p+1-n; s=[2,t]
    for k in range(2,8): s.append(t*s[-1]-p*s[-2])
    N7=p**7+1-s[7]; assert N7%n==0
    Q=N7//n; small={}; cof=Q
    for q in P:
        while cof%q==0: small[q]=small.get(q,0)+1; cof//=q
    print(nm)
    print('  Q bits',Q.bit_length(),'small factors',small,'| rest bits',cof.bit_length(),'prime?',isprime(cof))
    print('  n | Q ?',Q%n==0,' p%7',p%7,' n%7',n%7,' t%7',t%7,' (n-1)%7',(n-1)%7,' (n-1)%3',(n-1)%3)
    # embedding degree: small k direct
    x=1;kf=None
    for k in range(1,200001):
        x=x*p%n
        if x==1: kf=k;break
    print('  embedding degree <=200000?',kf)
    if (n-1)%7==0:
        print('  p is 7th power mod n (7 does NOT divide ord)?',pow(p,(n-1)//7,n)==1)
EOF
timeout 240 python3 e7.py