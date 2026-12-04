
from sympy import factorint, isprime, n_order
import time
C={'secp160k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,0x0100000000000000000001B8FA16DFAB9ACA16B6B3),
'secp192k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D),
'secp224k1':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7),
'secp256k1':(2**256-2**32-977,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141)}
for nm,(p,n) in C.items():
    t=p+1-n; s=[2,t]
    for k in range(2,8): s.append(t*s[-1]-p*s[-2])
    N7=p**7+1-s[7]; Q=N7//n; assert N7%n==0
    f=factorint(Q,limit=10**6)
    small={q:e for q,e in f.items() if q<10**6}
    cof=Q
    for q,e in small.items(): cof//=q**e
    print(nm,'| Q bits',Q.bit_length(),'| small factors',small,'| cofactor prime?',isprime(cof),cof.bit_length())
    print('   n-1 mod 7:',(n-1)%7,' t mod 7:',t%7,' n mod 7:',n%7)
    t0=time.time()
    try:
        k=n_order(p%n,n); print('   embedding degree bits:',k.bit_length(),' 7|k:',k%7==0,' (%.1fs)'%(time.time()-t0))
    except Exception as e: print('   emb err',e)
