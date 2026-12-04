cd /home/claude && cat > asc.py <<'EOF'
X={'160':0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62,'192':0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66,'224/256':0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63}
def pr(bs): return sum(32<=b<127 for b in bs)/len(bs)
for nm,v in X.items():
    best=[]
    for sh in range(8):
        w=v<<sh; bs=w.to_bytes((w.bit_length()+7)//8,'big')
        best.append((round(pr(bs),2),sh,''.join(chr(b) if 32<=b<127 else '.' for b in bs)))
    # 7-bit packing
    for sh in range(7):
        bits=bin(v)[2:]; bits='0'*sh+bits; bits=bits+'0'*((-len(bits))%7)
        bs=[int(bits[i:i+7],2) for i in range(0,len(bits),7)]
        best.append((round(pr(bs),2),'7bit+%d'%sh,''.join(chr(b) if 32<=b<127 else '.' for b in bs)))
    best.sort(reverse=True)
    print(nm); [print('  ',b) for b in best[:3]]
import os
r=[pr(os.urandom(21)) for _ in range(20000)]
print('random 21 bytes: mean printable',round(sum(r)/len(r),2),' 8-bit;  7-bit random expectation ~0.74')
EOF
python3 asc.py