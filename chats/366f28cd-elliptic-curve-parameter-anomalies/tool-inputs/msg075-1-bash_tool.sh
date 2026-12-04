cd /home/claude && cat > seed.py <<'EOF'
X={160:0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62,192:0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66,224:0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63,256:0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63}
P={160:(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,0x0100000000000000000001B8FA16DFAB9ACA16B6B3,7),
192:(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D,3),
224:(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7,5),
256:(2**256-2**32-977,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141,7)}
for k,v in X.items(): print(k,v.bit_length(),hex(v),len(hex(v))-2,'hex digits')
X0=X[256];W=X[192]
# shared low bits
for a in (160,192):
    d=X[a]^X0; print(a,'xor X0:',hex(d),' agree on low bits up to',(d&-d).bit_length()-1 if d else 'all')
low=lambda v,b:(v>>4)&((1<<b)-1)
for b in (152,156,160,164):
    print('shared middle (drop last nibble) width',b,':',len({low(v,b) for v in X.values()})==1)
print('prefixes (above 156-bit core+nibble):',{k:hex(v>>160) for k,v in X.items()},' last nibble:',{k:v&15 for k,v in X.items()})
# remainder models
print('--- is the smaller value a remainder of a bigger one?')
for big,nm in ((W,'X192'),(X0,'X0')):
    for k in (160,224,256,192):
        p,n,b=P[k]
        for mod,ml in ((p,'p'),(n,'n'),(1<<k,'2^k'),(1<<(X[k].bit_length()),'2^bitlen')):
            r=big%mod
            if r==X[k] and big!=X[k]: print('  MATCH',nm,'mod',ml,k)
            elif abs(r-X[k])<64 and big!=X[k]: print('  near',nm,'mod',ml,k,'diff',r-X[k])
print('X192 mod 2^166 - X0 =',(W%(1<<166))-X0, '| X192>>168 =',hex(W>>168))
print('X0 mod 2^160 - X160 =',hex((X0%(1<<160))-X[160]))
# counter model: which last-nibble offsets put x on curve
print('--- offsets j (last hex digit) that give a point on the curve')
for k in X:
    p,n,b=P[k]; base=X[k]&~15
    ok=[j for j in range(16) if pow(((base+j)**3+b)%p,(p-1)//2,p)==1]
    print(k,'used',X[k]&15,'valid',ok)
EOF
python3 seed.py