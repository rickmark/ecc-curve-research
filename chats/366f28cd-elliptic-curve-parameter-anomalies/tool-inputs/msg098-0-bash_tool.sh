cd /home/claude && cat > c301.py <<'EOF'
# composite of 7 and 43 = 301. Already know 301 fails as embedding degree. 
# Test every other way 301 could act.
from sympy import isprime, n_order, gcd, divisors
core=0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6
C={'160':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73,7,0x0100000000000000000001B8FA16DFAB9ACA16B6B3),
'192':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37,3,0xFFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D),
'224':(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFE56D,5,0x010000000000000000000000000001DCE8D2EC6184CAF0A971769FB1F7),
'256':(2**256-2**32-977,7,0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141)}
print('301 = 7*43 ; prime?',isprime(301),' 1806/301 =',1806//301,' 1806 = 6*301')
print('core % 301 =',core%301,' core % 7 =',core%7,' core % 43 =',core%43,' core divisible by 301?',core%301==0)
for k,(p,b,n) in C.items():
    print(k, 'p%301',p%301,'n%301',n%301,'(p-1)%301',(p-1)%301,'(n-1)%301',(n-1)%301,'(p+1)%301',(p+1)%301)
    print('   ord_301(p) =',n_order(p%301,301),' ord_301(2)=',n_order(2,301),' does 301|p^k-1 small k:',[d for d in divisors(n-1) if d<=2000 and pow(p,d,n)==1][:5] or 'none<=2000')
# 301st roots: p ≡ 1 mod 301 would be the analogue of the mod-7 rule. check.
print('\nAnalogue of mod-7 rule at 301 and 43:')
for k,(p,b,n) in C.items():
    print(k,'p%43',p%43,'p%7',p%7,'p%301',p%301)
EOF
python3 c301.py