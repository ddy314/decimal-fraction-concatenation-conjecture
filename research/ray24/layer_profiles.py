"""Optimize nested intervals for the two Kummer tests. Exploratory floats only."""
import math
from sympy import totient

def profile(n,w,h,loss,nmax=16):
    # Integrate min(u/2,1-u/2) w - h - loss, only on its positive locus.
    value = -w*int(totient(n))*math.log(2)/4
    result = []
    for j in range(nmax):
        a = 2*(h/n+loss(j))/w
        if a>=1:break
        result.append(a)
        value -= w*math.log(a*(2-a))/2
    return value,result

def find(n,fn):
    lo,hi = 0.,1.
    for _ in range(48):
        d=(lo+hi)/2
        w,h,loss=fn(n,d)
        if w>0 and profile(n,w,h,loss)[0]>0:
            lo = d
        else:hi=d
    return lo,profile(n,*fn(n,lo))[1]

def main():
    # Each entry accounts for log radical per unit of coefficient height.
    tests = dict(angular=lambda n,d:(1,1+d,lambda j:(j//2*4+2*(1.5-1/n)*(j%2))*d),
                 root=lambda n,d:(.5-6*d,2+6*d,lambda j:(j//2+(1-1/n)*(j%2))*6*d),
                 root_prime_to_ten=lambda n,d:(.5,2+6*d,lambda j:(j//2+(1-1/n)*(j%2))*6*d),
                 root_both_signs=lambda n,d:(.5-3*d,2+6*d,lambda j:((j+1)//2)*5*d),
                 root_modulus=lambda n,d:(.5-3*d,2+4*d,lambda j:((j+1)//2)*3*d))
    for name,fn in tests.items():
        best = max((find(n,fn),n) for n in range(5,220))
        ((d,slots),n) = best
        print(name,n,round(d,6),round(1/d,3),[round(x,3) for x in slots])

if __name__ == '__main__':
    main()
