from sympy import integer_nthroot, nthroot_mod, sqrt_mod
from mpmath import mp, mpf, sqrt, cbrt, pi, e, log, phi
C={
'secp160k1':(2**160-2**32-21389,7,0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62),
'secp192k1':(2**192-2**32-4553,3,0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66),
'secp224k1':(2**224-2**32-6803,5,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63),
'secp256k1':(2**256-2**32-977,7,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63),
}
def sz(v,p):
 v%=p; m=min(v,p-v); return m.bit_length()
print("== integer tests")
seen=set()
for k,(p,b,x) in C.items():
 if x in seen: continue
 seen.add(x)
 for nm,val in [('x',x),('x-1',x-1),('x+1',x+1),('x>>4',x>>4),('x&~15',x&~15)]:
  for r in (2,3,5,7):
   rt,ex=integer_nthroot(val,r)
   if ex: print(k,nm,'is perfect',r,'th power')
 print(k,'no perfect powers among x, x±1, x>>4 (r=2,3,5,7)' )
print("== modular: signed bit-size of derived values (field bits shown; 'small' means far below)")
for k,(p,b,x) in C.items():
 pb=p.bit_length()
 beta=[r for r in nthroot_mod(1,3,p,all_roots=True) if r!=1]
 y=sqrt_mod((x**3+b)%p,p)
 out={'x^2':x*x,'x^3':x**3,'1/x':pow(x,-1,p),'y':y,'1/y':pow(y,-1,p),'beta*x':beta[0]*x,'beta^2*x':beta[1]*x,'x^3+b':x**3+b}
 sq=sqrt_mod(x,p,all_roots=True) or []
 for i,s in enumerate(sq[:1]): out['sqrt(x)']=s
 cr=nthroot_mod(x,3,p,all_roots=True) or []
 for i,s in enumerate(cr): out['cbrt(x)#%d'%i]=s
 for small in range(2,12):
  for r in (2,3):
   rr=nthroot_mod(small,r,p,all_roots=True) or []
   for s in rr:
    if s==x or (p-s)==x: print(k,'x IS root',r,'of',small)
 print(k,pb,'bits; x is QR:',bool(sq),' x is cubic residue:',bool(cr))
 print(' ',{n:sz(v,p) for n,v in out.items()})
print("== leading-digit match against root constants")
mp.dps=70
consts={}
for n in range(2,40):
 consts['sqrt(%d)'%n]=sqrt(n); consts['cbrt(%d)'%n]=cbrt(n)
consts.update({'pi':pi,'e':e,'phi':phi,'ln2':log(2)})
seen=set()
for k,(p,b,x) in C.items():
 if x in seen: continue
 seen.add(x)
 best=[]
 for nm,c in consts.items():
  for xv,xn in [(mpf(x),'x'),(1/mpf(x),'1/x')]:
   a=log(xv,2); a=a-int(a) if a>0 else a-int(a)+1
   cb=log(c,2); cb=cb-int(cb)
   d=abs(2**a/2**cb-1)
   best.append((d,nm,xn))
 best.sort()
 print(k,[(n,xn,'%.1e'%float(d)) for d,n,xn in best[:3]])
