cd /home/claude && cat > pm1.py <<'EOF'
from sympy import isprime, primerange, factorint
C={'secp160k1':0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,
'secp192k1':0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,
'secp224k1':0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,
'secp256k1':2**256-2**32-977}
P=list(primerange(2,5*10**6))
def split(m):
    f={}
    for q in P:
        while m%q==0: f[q]=f.get(q,0)+1; m//=q
    return f,m
for nm,p in C.items():
    for lab,m in (('p-1',p-1),('p+1',p+1)):
        f,r=split(m)
        print(nm,lab,f,'| rest bits',r.bit_length(),'prime' if isprime(r) else 'composite')
    print('  (p-1)/42 prime?',isprime((p-1)//42),' (p-1)/2 prime?',isprime((p-1)//2))
EOF
timeout 200 python3 pm1.py