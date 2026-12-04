import random
def clmod(a,b):
 db=b.bit_length()
 while a.bit_length()>=db: a^=b<<(a.bit_length()-db)
 return a
V={'160':0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62,'192':0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66,'224/256':0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63}
def hits(v,kmin=6,kmax=64):
 n=v.bit_length(); out=[]
 for k in range(kmin,kmax+1):
  g=v>>(n-k)
  # strip trailing zero bits of g (shift-invariance): divisor = odd part
  while g%2==0: g>>=1
  if g.bit_length()<kmin: continue
  if clmod(v,g)==0: out.append((k,hex(g)))
 return out
print("== A. leading k bits of the value (any shift) dividing the whole value, k=6..64")
for k,v in V.items(): print(k,hits(v))
print("== B. same, but allowing any final hex digit; shows which digit(s) would work")
for k,v in V.items():
 res=[]
 n=v.bit_length()
 for kk in range(6,65):
  g=v>>(n-kk)
  while g%2==0: g>>=1
  if g.bit_length()<6: continue
  ds=[d for d in range(16) if clmod((v&~15)|d,g)==0]
  if ds: res.append((kk,hex(g),ds))
 print(k,'actual digit',v&15,res)
print("== C. 0x3b7 as the modulus on the other two, with shifts of the value")
for k in ('160','192'):
 v=V[k]
 print(k,'rem mod 0x3b7:',hex(clmod(v,0x3b7)),'| after dropping s low bits, s with rem 0:',[s for s in range(0,64) if clmod(v>>s,0x3b7)==0],'| dropping s top bits:',[s for s in range(0,64) if clmod(v&((1<<(v.bit_length()-s))-1),0x3b7)==0])
print("== D. 192 minus the embedded 256 value: extra part")
e=V['192']^V['224/256']; print(hex(e), 'top part',hex(e>>168),'low part',hex(e&0xff))
print("== E. baseline: how often does test A hit (k>=8) on random values of the same sizes")
random.seed(7); N=20000
for bits in (159,166,187):
 c=0
 for _ in range(N):
  v=random.getrandbits(bits)|(1<<(bits-1))
  if any(kk>=8 for kk,_ in hits(v,8,64)): c+=1
 print(bits,'bits: %.2f%% of random values have some hit with k>=8'%(100*c/N))
