cd /home/claude && cat > s2.py <<'EOF'
from sympy import factorint
core=0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6
X={'160':0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62,'192':0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66,'224/256':0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63}
print('core % 1806 =',core%1806,'| core % 42',core%42,'| core % 43',core%43, '| core % 1807',core%1807)
sl={'core (152b)':core,'core>>1':core>>1,'core w/o top nibble':core&((1<<148)-1)}
for k,v in X.items():
    sl['x('+k+')']=v; sl['x('+k+')>>4']=v>>4; sl['x('+k+') low160']=v&((1<<160)-1); sl['x('+k+') &~15']=v&~15
for nm,v in sl.items():
    print(f'{nm:22s} mod 2,3,7,43 = {v%2},{v%3},{v%7},{v%43}', ' <-- div by 1806' if v%1806==0 else '')
import random
random.seed(1); N=200000; c=sum(1 for _ in range(N) if random.getrandbits(152)%1806==0); print('random 152-bit divisible by 1806:',c,'of',N,'~1 in',N//max(c,1))
try:
    print('core/1806 further:',factorint(core//1806,limit=10**7))
except Exception as ex: print(ex)
EOF
timeout 120 python3 s2.py