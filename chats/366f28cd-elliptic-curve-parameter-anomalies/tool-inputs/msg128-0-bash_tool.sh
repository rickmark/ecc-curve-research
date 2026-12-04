cd /home/claude && cat > verify.py <<'EOF'
# Verify binary doubling: check 2*(G/2) == G on sect163k1 and sect233k1 using a clean implementation.
def make(m, red, a):
    def fmul(x,y):
        r=0
        while y:
            if y&1: r^=x
            y>>=1; x<<=1
            if (x>>m)&1: x^=red
        return r
    def fpow(x,e):
        r=1
        while e:
            if e&1: r=fmul(r,x)
            x=fmul(x,x); e>>=1
        return r
    def finv(x): return fpow(x,(1<<m)-2)
    def dbl(P):
        if P is None: return None
        x1,y1=P
        if x1==0: return None
        l=x1 ^ fmul(y1,finv(x1))
        x3=fmul(l,l)^l^a
        y3=fmul(x1,x1)^fmul(l^1,x3)
        return (x3,y3)
    def add(P,Q):
        if P is None: return Q
        if Q is None: return P
        if P==Q: return dbl(P)
        x1,y1=P; x2,y2=Q
        if x1==x2: return None
        l=fmul(y1^y2, finv(x1^x2))
        x3=fmul(l,l)^l^x1^x2^a
        y3=fmul(l,x1^x3)^x3^y1
        return (x3,y3)
    def mul(k,P):
        R=None; Q=P
        while k:
            if k&1: R=add(R,Q)
            Q=dbl(Q); k>>=1
        return R
    return dbl,add,mul
T={'sect163k1':(163,(1<<163)|(1<<7)|(1<<6)|(1<<3)|1,1,
  0x02FE13C0537BBC11ACAA07D793DE4E6D5E5C94EEE8,0x0289070FB05D38FF58321F2E800536D538CCDAA3D9,
  0x04000000000000000000020108A2E0CC0D99F8A5EF),
'sect233k1':(233,(1<<233)|(1<<74)|1,0,
  0x017232BA853A7E731AF129F22FF4149563A419C26BF50A4C9D6EEFAD6126,0x01DB537DECE819B7F70F555A67C427A8CD9BF18AEB9B56E0C11056FAE6A3,
  0x8000000000000000000000000000069D5BB915BCD46EFB1AD5F173ABDF)}
for nm,(m,red,a,gx,gy,n) in T.items():
    dbl,add,mul=make(m,red,a)
    # confirm G on curve: y^2+xy = x^3+a x^2+1
    def fmul(x,y,m=m,red=red):
        r=0
        while y:
            if y&1:r^=x
            y>>=1;x<<=1
            if (x>>m)&1:x^=red
        return r
    lhs=fmul(gy,gy)^fmul(gx,gy); rhs=fmul(fmul(gx,gx),gx)^fmul(a,fmul(gx,gx))^1
    on=lhs==rhs
    H=mul((n+1)//2,(gx,gy))
    back=dbl(H)
    print(nm,'G on curve',on,'| 2*(G/2)==G',back==(gx,gy),'| x(G/2)',hex(H[0]))
EOF
python3 verify.py