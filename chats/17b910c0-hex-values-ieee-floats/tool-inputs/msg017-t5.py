import random
from sympy import factorint
def cldivmod(a,b):
 q=0; db=b.bit_length()
 while a.bit_length()>=db:
  s=a.bit_length()-db; q^=1<<s; a^=b<<s
 return q,a
def clmul(a,b):
 r=0
 while b:
  if b&1: r^=a
  a<<=1; b>>=1
 return r
V=0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63
v160=0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62
v192=0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66
L=0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c60
q,r=cldivmod(V,0x3b7); print('V /cl 0x3b7: rem',hex(r)); print(' Q=',hex(q), q.bit_length(),'bits'); assert clmul(q,0x3b7)==V
q2,r2=cldivmod(L|3,0x3b7); print('tail(..63) /cl 0x3b7 rem',hex(r2),' quotient',hex(q2))
print('remainders of tail L|d mod 0x3b7 for d=0..f:',[hex(cldivmod(L|d,0x3b7)[1]) for d in range(16)])
print('v192 mod 0x3b7:',hex(cldivmod(v192,0x3b7)[1]),' v192 mod 0x554123b7:',hex(cldivmod(v192,0x554123b7)[1]),' tail6 mod 0x554123b7:',hex(cldivmod(L|6,0x554123b7)[1]))
print('v160 mod 0x3b7:',hex(cldivmod(v160,0x3b7)[1]))
# which d make prefix divide tail, for 192's prefix
print('192: d with 0x554123b7 | tail:',[d for d in range(16) if cldivmod(L|d,0x554123b7)[1]==0])
# integer side
print('V % 951 =',V%951,' V%3=',V%3,' V%317=',V%317)
for nm,v in [('V',V),('v160',v160),('v192',v192)]:
 print(nm,'small integer factors:',factorint(v,limit=10**6))
# quotient structure
print('Q binary popcount',bin(q).count('1'),'of',q.bit_length())
# chance check
random.seed(1); n=200000; hits=0
for _ in range(n):
 t=random.getrandbits(156)
 if cldivmod(t,0x3b7)[1]==0: hits+=1
print('random 156-bit tails divisible by 0x3b7: %d / %d (expect 1/512=%.0f)'%(hits,n,n/512))
