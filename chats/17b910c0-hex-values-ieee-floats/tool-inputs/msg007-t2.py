C={
'secp160k1':(2**160-2**32-21389,7,0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62),
'secp192k1':(2**192-2**32-4553,3,0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66),
'secp224k1':(2**224-2**32-6803,5,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63),
'secp256k1':(2**256-2**32-977,7,0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63),
}
def on(x,p,b): return pow((x**3+b)%p,(p-1)//2,p)==1
V=C['secp256k1'][2]
L=V & ((1<<156)-1) & ~0xf # shared low 156 bits, last nibble zeroed
print('L=%x'%L)
print("== V+k (k=-3..12) on each curve (V = 256k1 value, ends 3)")
for k,(p,b,h) in C.items():
 print(k, ''.join('Y' if (V+d)<p and on(V+d,p,b) else ('>' if V+d>=p else '.') for d in range(-3,13)))
p,b,h=C['secp160k1']
print("== 160k1: truncations of V")
for name,x in [('V mod 2^160',V%2**160),('V mod 2^159',V%2**159),('V mod 2^158',V%2**158),('V mod 2^157',V%2**157),('V mod 2^156',V%2**156),('V mod p',V%p)]:
 print(name,'%x'%x, [ (d,on(x+d,p,b)) for d in (-1,0,1,2,3)])
print("== 160k1: top nibble n with tail L+d ; rows d=0..6 (last digit), cols n=0..f")
for d in range(0,7):
 print(d, ''.join('Y' if on((n<<156)+L+d,p,b) else '.' for n in range(16)))
print("== 192k1 without its extra prefix: prefix variants, last digit 0..f")
p,b,h=C['secp192k1']
for name,pre in [('3b7',0x3b7),('23b7',0x23b7),('123b7',0x123b7),('4123b7',0x4123b7),('54123b7',0x54123b7),('554123b7',0x554123b7),('4',4),('none',0)]:
 print('%10s'%name, ''.join('Y' if on((pre<<156)+L+d,p,b) else '.' for d in range(16)))
print("== 224/256 with other prefixes, last digit 0..f")
for c in ('secp224k1','secp256k1'):
 p,b,h=C[c]
 for name,pre in [('none',0),('4',4),('7',7),('b7',0xb7),('3b7',0x3b7),('554123b7',0x554123b7)]:
  print(c,'%10s'%name, ''.join('Y' if on((pre<<156)+L+d,p,b) else '.' for d in range(16)))
