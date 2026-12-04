cd /home/claude && cat > kp.py <<'EOF'
from sympy import isprime, factorint, primerange
C={'160':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,0x0100000000000000000001B8FA16DFAB9ACA16B6B3),
'192':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D),
'224':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7),
'256':(2**256-2**32-977,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141)}
mods={'1806':1806,'12642(1806*7)':12642,'9030(1806*5)':9030,'210(2.3.5.7)':210,'9030(2.3.5.7.43)':2*3*5*7*43}
# For each curve, is p or n of the form k*M +-1 ? trivially yes for some k; the question is whether k is small/round/structured.
for k,(p,n) in C.items():
    print('==',k)
    for nm,M in mods.items():
        for lab,v in (('p',p),('n',n)):
            kk,r=divmod(v,M)
            off = r if r<=M//2 else r-M   # signed distance to nearest multiple
            if abs(off)<=1:
                print(f'   {lab} = {kk}*{nm} + {off}   k prime? {isprime(kk)}  k factors {factorint(kk, limit=10**6)}')
EOF
python3 kp.py
echo "---- primes of form k*M +- 1 with structured k, near 160-256 bit sizes ----"
cat > kp2.py <<'EOF'
from sympy import isprime, factorint
# independent search: for M=1806 and 12642, which k near 2^156/M give k*M+-1 prime AND k with special form
for M in (1806,12642,210):
    print('M=',M)
    cnt=0
    base=(1<<156)//M
    for k in range(base,base+4000):
        for s in (1,-1):
            v=k*M+s
            if isprime(v) and isprime(k):
                cnt+=1
                if cnt<=3: print('   k prime, v=k*M%+d prime, bits %d'%(s,v.bit_length()))
    print('   count k-prime & v-prime in 4000 window:',cnt)
EOF
python3 kp2.py