cd /home/claude && cat > bin.py <<'EOF'
# Binary Koblitz curves sect_k1: y^2+xy = x^3 + a x^2 + 1, a in {0,1}, over GF(2^m).
# SEC2 params. We work in GF(2^m) with the field poly from the standard.
# m, redpoly (as int), a, Gx, Gy, n, h
C={
'sect163k1':(163, (1<<163)|(1<<7)|(1<<6)|(1<<3)|1, 1,
  0x02FE13C0537BBC11ACAA07D793DE4E6D5E5C94EEE8, 0x0289070FB05D38FF58321F2E800536D538CCDAA3D9,
  0x04000000000000000000020108A2E0CC0D99F8A5EF, 2),
'sect233k1':(233, (1<<233)|(1<<74)|1, 0,
  0x017232BA853A7E731AF129F22FF4149563A419C26BF50A4C9D6EEFAD6126, 0x01DB537DECE819B7F70F555A67C427A8CD9BF18AEB9B56E0C11056FAE6A3,
  0x8000000000000000000000000000069D5BB915BCD46EFB1AD5F173ABDF, 4),
'sect239k1':(239, (1<<239)|(1<<158)|1, 0,
  0x29A0B6A887A983E9730988A68727A8B2D126C44CC2CC7B2A6555193035DC, 0x76310804F12E549BDB011C103089E73510ACB275FC312A5DC6B76553F0CA,
  0x2000000000000000000000000000005A79FEC67CB6E91F1C1DA800E478A5, 4),
'sect283k1':(283, (1<<283)|(1<<12)|(1<<7)|(1<<5)|1, 0,
  0x0503213F78CA44883F1A3B8162F188E553CD265F23C1567A16876913B0C2AC2458492836, 0x01CCDA380F1C9E318D90F95D07E5426FE87E45C0E8184698E45962364E34116177DD2259,
  0x01FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFE9AE2ED07577265DFF7F94451E061E163C61, 4),
'sect409k1':(409, (1<<409)|(1<<87)|1, 0,
  0x0060F05F658F49C1AD3AB1890F7184210EFD0987E307C84C27ACCFB8F9F67CC2C460189EB5AAAA62EE222EB1B35540CFE9023746, 0x01E369050B7C4E42ACBA1DACBF04299C3460782F918EA427E6325165E9EA10E3DA5F6C42E9C55215AA9CA27A5863EC48D8E0286B,
  0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFE5F83B2D4EA20400EC4557D5ED3E3E7CA5B4B5C83B8E01E5FCF,4),
'sect571k1':(571,(1<<571)|(1<<10)|(1<<5)|(1<<2)|1,0,
  0x026EB7A859923FBC82189631F8103FE4AC9CA2970012D5D46024804801841CA44370958493B205E647DA304DB4CEB08CBBD1BA39494776FB988B47174DCA88C7E2945283A01C8972, 0x0349DC807F4FBF374F4AEADE3BCA95314DD58CEC9F307A54FFC61EFC006D8A2C9D4979C0AC44AEA74FBEBBB9F772AEDCB620B01A7BA7AF1B320430C8591984F601CD4C143EF1C7A3,
  0x020000000000000000000000000000000000000000000000000000000000000000000000131850E1F19A63E4B391A8DB917F4138B630D84BE5D639381E91DEB45CFE778F637C1001,4)}
def mul2(k,P,m,red,a):
    # GF(2^m) binary curve point mult
    def fmul(x,y):
        r=0
        while y:
            if y&1: r^=x
            y>>=1; x<<=1
            if x>>m & 1: x^=red
        return r
    def finv(x):
        return fpow(x,(1<<m)-2)
    def fpow(x,e):
        r=1
        while e:
            if e&1: r=fmul(r,x)
            x=fmul(x,x); e>>=1
        return r
    def padd(P,Q):
        if P is None:return Q
        if Q is None:return P
        x1,y1=P;x2,y2=Q
        if x1==x2 and (y1^y2)==0 and (fmul(0,0)==0) and P==Q:
            if x1==0:return None
            l=x1 ^ fmul(y1,finv(x1))
            x3=fmul(l,l)^l^a
            y3=fmul(x1,x1)^fmul(l^1,x3)
            return (x3,y3)
        if x1==x2:
            if x1==0:return None
            if y1==(x2^y2) or P==Q:
                if P==Q:
                    if x1==0:return None
                    l=x1^fmul(y1,finv(x1)); x3=fmul(l,l)^l^a; y3=fmul(x1,x1)^fmul(l^1,x3); return (x3,y3)
                return None
        if x1==x2: return None
        l=fmul(y1^y2, finv(x1^x2))
        x3=fmul(l,l)^l^x1^x2^a
        y3=fmul(l,x1^x3)^x3^y1
        return (x3,y3)
    R=None; Q=P
    while k:
        if k&1: R=padd(R,Q)
        Q=padd(Q,Q); k>>=1
    return R
for nm,(m,red,a,gx,gy,n,h) in C.items():
    H=mul2((n+1)//2,(gx,gy),m,red,a)
    if H: print(nm, 'm',m,'a',a,'x(G/2) bits',H[0].bit_length(),hex(H[0])[:40])
    else: print(nm,'H none')
EOF
timeout 200 python3 bin.py