from sympy import isprime
import random
cur=['160','192','224','256']
k=[160,192,224,256]
c=[21389,4553,6803,977]
b=[7,3,5,7]
p=[2**kk-2**32-cc for kk,cc in zip(k,c)]
n=[0x0100000000000000000001B8FA16DFAB9ACA16B6B3,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141]
assert all(isprime(v) for v in p+n)
x=[0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62,0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63]
A=[0x4,0x554123b7,0x3b7,0x3b7]
t=[pp+1-nn for pp,nn in zip(p,n)]
digit=[2,6,3,3]
Q={'field bits k':k,'k/32':[v//32 for v in k],'c':c,'b':b,'p':p,'n':n,'trace t':t,'prefix A':A,'x(G/2)':x,'x>>4':[v>>4 for v in x],'bitlen x':[v.bit_length() for v in x],'p-1':[v-1 for v in p],'n-1':[v-1 for v in n],'(p-1)/6':[(v-1)//6 for v in p]}
print("quantities mod 7:")
for nm,q in Q.items(): print(' %-12s'%nm,[v%7 for v in q])
print("targets: digit",digit," B",[d-3 for d in digit]," counter",[d-2 for d in digit])
def score(q,m):
 # best number of curves where q - digit is the same constant mod m
 diffs=[(qi-di)%m for qi,di in zip(q,digit)]
 best=max(diffs.count(v) for v in set(diffs))
 return best,diffs
print("\n== matches: Q ≡ digit + const (mod m), m=5..16")
for nm,q in Q.items():
 for m in range(5,17):
  s,d=score(q,m)
  if s>=3: print(' %-12s mod %2d : %d of 4 (offsets %s)'%(nm,m,s,d))
# baseline: random quantity sets
random.seed(3); N=20000; c3=c4=0
trials=len(Q)*12
for _ in range(N):
 h3=h4=False
 for _ in range(len(Q)):
  q=[random.getrandbits(64) for _ in range(4)]
  for m in range(5,17):
   s,_d=score(q,m)
   if s==4: h4=True
   if s>=3: h3=True
 c3+=h3; c4+=h4
print("\nbaseline over the same number of (quantity, modulus) tries with random quantities:")
print(" some 3-of-4 match: %.0f%% some 4-of-4 match: %.1f%%"%(100*c3/N,100*c4/N))
