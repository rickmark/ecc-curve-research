cd /home/claude && cat > h.py <<'EOF'
import hashlib, itertools
from sympy import isprime, primerange
core='8ce563f89a0ed9414f5aa28ad0d96d6795f9c6'
X0=0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63
print('X0 prime?',isprime(X0),' core prime?',isprime(int(core,16)))
for nm,v in (('X0',X0),('core',int(core,16))):
    f={};m=v
    for q in primerange(2,10**6):
        while m%q==0: f[q]=f.get(q,0)+1;m//=q
    print(nm,'small factors',f,'rest bits',m.bit_length(),isprime(m))
# constants
from mpmath import mp, mpf, pi, e, sqrt, log, phi, cbrt, euler, catalan, floor
mp.prec=4*60000+64
def hexfrac(x,n=60000):
    x=x-floor(x); return '%x'%int(floor(x*mpf(16)**n))
key=core[:9]
for nm,c in (('pi',+pi),('e',+e),('sqrt2',sqrt(2)),('sqrt3',sqrt(3)),('sqrt5',sqrt(5)),('sqrt7',sqrt(7)),('ln2',log(2)),('phi',+phi),('cbrt2',cbrt(2)),('cbrt3',cbrt(3)),('cbrt7',cbrt(7)),('euler',+euler)):
    h=hexfrac(c); print(nm,'hit' if key in h else '-',end=' | ')
print()
# small dictionary of hashes
words=['secp256k1','secp224k1','secp192k1','secp160k1','Certicom','certicom','Koblitz','koblitz','SECG','secg','SEC 2','SEC2','Minghua Qu','MinghuaQu','Scott Vanstone','Vanstone','Robert Gallant','Gallant','Robert Lambert','Lambert','Daniel Brown','GLV','generator','base point','G','ECC','elliptic curve','Certicom Corp','Certicom Research','Standards for Efficient Cryptography','Standards for Efficient Cryptography Group','Koblitz curve','secp','k1','1999','2000','NSA','Jerry Solinas','Solinas','Neal Koblitz','Alfred Menezes','Menezes','MQV','Mississauga','Waterloo','Hello','test','seed','0','1','2','3','5','7','']
cands=set()
for w in words:
    for v in (w,w.upper(),w.lower(),w+'\n',w+'\0',w.replace(' ','')):
        cands.add(v.encode())
for i in range(0,70000): cands.add(str(i).encode()); 
for i in range(0,70000): cands.add(i.to_bytes((i.bit_length()+7)//8 or 1,'big'))
hit=False
for c in cands:
    for hn in ('sha1','md5','sha256','ripemd160'):
        try: d=hashlib.new(hn,c).hexdigest()
        except Exception: continue
        if core[:10] in d: print('HIT',hn,c,d); hit=True
print('hash candidates tried:',len(cands),'hit' if hit else 'no hits')
EOF
timeout 250 python3 h.py