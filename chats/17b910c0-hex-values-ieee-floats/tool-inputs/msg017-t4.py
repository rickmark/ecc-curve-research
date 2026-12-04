from sympy import Poly, symbols, GF, factor_list, gcd
x=symbols('x')
def P(n): return Poly([int(c) for c in bin(n)[2:]], x, modulus=2)
def I(p): return int(''.join(str(int(c)%2) for c in p.all_coeffs()),2) if not p.is_zero else 0
def fac(n):
 c,fs=P(n).factor_list()
 return ' * '.join(('%s'%hex(I(f)))+('^%d'%e if e>1 else '') for f,e in sorted(fs,key=lambda t:I(t[0])))
V={'160':0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62,'192':0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66,'224/256':0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63}
print("== binary, right-aligned")
w=max(v.bit_length() for v in V.values())
for k,v in V.items():
 print('%8s'%k, bin(v)[2:].rjust(w), v.bit_length(), 'popcount',bin(v).count('1'))
print("== prefixes in binary")
for nm,a in [('160',0x4),('224/256',0x3b7),('192',0x554123b7),('192 extra',0x55412)]:
 print('%10s'%nm, bin(a)[2:], 'bits',a.bit_length(),'popcount',bin(a).count('1'),'dec',a)
print("== GF(2)[x] factorizations (factors shown as hex bitmasks)")
for nm,a in [('4',0x4),('3b7',0x3b7),('554123b7',0x554123b7),('55412',0x55412),('3b3 (=3b7^4)',0x3b3)]:
 print('%14s'%nm, fac(a))
L=0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c60
for nm,a in [('L(base ..60)',L),('L|2',L|2),('L|3',L|3),('L|6',L|6)]+[(k,v) for k,v in V.items()]:
 print('%14s'%nm, fac(a))
print("== gcds in GF(2)[x]")
ks=list(V)
for i in range(3):
 for j in range(i+1,3):
  print(ks[i],ks[j],hex(I(gcd(P(V[ks[i]]),P(V[ks[j]])))))
print("== reduce values mod SEC2 binary field polys")
fields={'163':(163,[7,6,3,0]),'233':(233,[74,0]),'239':(239,[158,0]),'283':(283,[12,7,5,0]),'409':(409,[87,0]),'571':(571,[10,5,2,0])}
print(' all values have degree < 163, so reduction is a no-op in every SEC 2 binary field')
