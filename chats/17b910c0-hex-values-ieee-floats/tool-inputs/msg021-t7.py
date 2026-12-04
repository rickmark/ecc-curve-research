def clmod(a,b):
 db=b.bit_length()
 while a.bit_length()>=db: a^=b<<(a.bit_length()-db)
 return a
def clmul(a,b):
 r=0
 while b:
  if b&1: r^=a
  a<<=1; b>>=1
 return r
V={'160':0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62,'192':0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66,'224/256':0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63}
A=0xf # (x+1)^3
Phi9=0x49
assert clmul(A,Phi9)==0x3b7
print('x^9+1 = (x+1)(x^2+x+1)(x^6+x^3+1):', hex(clmul(clmul(3,7),0x49)))
for k,v in V.items():
 print(k,'actual digit',v&15)
 for nm,g in [('(x+1)',3),('(x+1)^2',5),('(x+1)^3',0xf),('Phi9',0x49),('0x3b7',0x3b7)]:
  print(' %-8s rem(actual)=%-5s digits giving rem 0: %s'%(nm,hex(clmod(v,g)),[d for d in range(16) if clmod((v&~15)|d,g)==0]))
