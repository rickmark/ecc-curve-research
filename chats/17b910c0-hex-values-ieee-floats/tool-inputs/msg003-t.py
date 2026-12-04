import struct
C={
'secp160k1':(2**160-2**32-21389,7,0x3B4C382CE37AA192A4019E763036F4F5DD4D7EBB,0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62),
'secp192k1':(2**192-2**32-4553,3,0xDB4FF10EC057E9AE26B07D0280B7F4341DA5D1B1EAE06C7D,0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66),
'secp224k1':(2**224-2**32-6803,5,0xA1455B334DF099DF30FC28A169A467E9E47075A90F7E650EB6B7A45C,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63),
'secp256k1':(2**256-2**32-977,7,0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63),
}
def qr(n,p): return pow(n%p,(p-1)//2,p)==1
def sqrt(n,p):
 n%=p
 if p%4==3: return pow(n,(p+1)//4,p)
 # tonelli
 q=p-1;s=0
 while q%2==0:q//=2;s+=1
 z=2
 while qr(z,p):z+=1
 m=s;c=pow(z,q,p);t=pow(n,q,p);r=pow(n,(q+1)//2,p)
 while t!=1:
  i=0;tt=t
  while tt!=1:tt=tt*tt%p;i+=1
  b=pow(c,1<<(m-i-1),p);m=i;c=b*b%p;t=t*c%p;r=r*b%p
 return r
for k,(p,b,gx,hx) in C.items():
 y=sqrt(hx**3+b,p)
 lam=3*hx*hx*pow(2*y,-1,p)%p
 x2=(lam*lam-2*hx)%p
 print(k,'bits',hx.bit_length(),'2H==G:',x2==gx)
 base=hx&~0xf
 print(' on-curve for last nibble:',''.join(('Y' if qr((base+i)**3+b,p) else '.') for i in range(16)))
# floats
h=bytes.fromhex('003b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63')
for off in range(0,8):
 for e in '<>':
  seg=h[off:]; n=len(seg)//8
  print(off,e,[ '%.4g'%v for v in struct.unpack(e+'%dd'%n,seg[:n*8])])
