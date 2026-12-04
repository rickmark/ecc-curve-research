
from sympy.ntheory.factor_ import factorint
def orders(p):
    # 4p = t^2+3s^2 via cornacchia on p = a^2+ab+b^2 style: use sympy
    from sympy.solvers.diophantine.diophantine import cornacchia
    sols=cornacchia(1,3,4*p)
    t,s=list(sols)[0]
    ts=[t,-t,(t+3*s)//2,-(t+3*s)//2,(t-3*s)//2,-(t-3*s)//2]
    return [p+1-x for x in ts]
def order_of(p,b):
    os_=orders(p)
    for _ in range(5):
        while True:
            x=random.randrange(p); r=(x**3+b)%p
            if pow(r,(p-1)//2,p)==1: break
        P=(x,sqrt_mod(r,p))
        os_=[o for o in os_ if mul(o,P,p) is None]
        if len(os_)==1:return os_[0]
    return os_
X0=0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63
p0=curves['secp160k1'][0]
print('secp160k1 c =',2**160-2**32-p0)
found=[]
c=1
while len(found)<6:
    p=2**160-2**32-c
    if isprime(p) and p%7==1:
        row=[]
        for b in (3,5,7):
            o=order_of(p,b)
            pr=isprime(o)
            sq=pow((X0**3+b)%p,(p-1)//2,p)==1
            row.append((b,pr,sq))
        found.append((c,row))
        print(c,row,'<-- used' if p==p0 else '')
    c+=2
