cd /home/claude && cat > gp.py <<'EOF'
# Embedding degree test: for an attack via GF(p^k), need k | ord_n(p) i.e. n | p^k - 1.
# 1806 = 2*3*7*43. Check whether 1806 (or its divisors) is the embedding degree, or divides it.
from sympy import divisors, n_order, factorint
C={'160':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,0x0100000000000000000001B8FA16DFAB9ACA16B6B3),
'192':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D),
'224':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7),
'256':(2**256-2**32-977,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141)}
for k,(p,n) in C.items():
    print(k)
    for d in [2,3,6,7,14,42,43,86,301,602,903,1806]:
        print(f'   k={d}: n | p^{d}-1 ?', pow(p,d,n)==1, '  7|k' if d%7==0 else '')
    # does any divisor of 1806 make p^k=1 mod n (would be embedding degree)
    hit=[d for d in divisors(1806) if pow(p,d,n)==1 and d>1]
    print('   divisors of 1806 that are embedding degrees:',hit or 'none')
EOF
python3 gp.py