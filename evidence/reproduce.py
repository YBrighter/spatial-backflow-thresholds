"""Packaging reimplementation of the inherited V11 certificate. Standard library only."""
from fractions import Fraction as Q
from math import factorial

def add(*ps):
    return [sum((p[i] for p in ps if i < len(p)), Q(0)) for i in range(max(map(len,ps)))]
def mul(p,q):
    result=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): result[i+j]+=x*y
    return result
def scale(p,s): return [s*x for x in p]
def derivative(p): return [i*x for i,x in enumerate(p) if i] or [Q(0)]
def integrate(p): return sum(x/Q(i+1) for i,x in enumerate(p))

def enclose(a,b,s):
    L=b-a; p=[b,-L]; c=[Q(1),L*(s+1/(2*b))]
    for n in range(79):
        x=(L*(n+1)**2*c[n+1]+s*s*L*L*(b*c[n]-(L*c[n-1] if n else 0)))/(b*(n+1)*(n+2))
        c.append(Q(round(x*10**60),10**60))
    c=scale(c,1/sum(c)); d=derivative(c)
    assert sum(c)==1 and b*d[0]==L*(b*s+Q(1,2))*c[0]
    residual=add(scale(derivative(mul(p,d)),1/L**2),scale(mul(p,c),-s*s))
    M=sum(abs(x) for x in residual)
    B=integrate(mul(p,add(scale(mul(d,d),1/L),scale(mul(c,c),L*s*s))))+(b*s+Q(1,2))*c[0]**2
    hi=a*s-Q(1,2)+B
    return hi-L**3*M*M/a,hi

def main():
    cases=[('1','2','0.06130239284748823896','0.06130239284748823897',(-15131,-15130),(5824,5825)),('1','1.1','0.01135933879253559910','0.01135933879253559911',(-14276,-14275),(5746,5747))]
    for a,b,l,h,neg,pos in cases:
        for s,want in [(l,neg),(h,pos)]:
            lo,hi=enclose(Q(a),Q(b),Q(s))
            assert (hi<0 if s==l else lo>0)
            got=((lo*10**24).__floor__(),(hi*10**24).__ceil__())
            assert got==want
            print(f'band [{a},{b}], sigma={s}: outward numerator /10^24 {got}, exact sign PASS')
        print(f'OPEN ROOT BRACKET {l} < sigma_c < {h}')
    p=list(map(Q,['1.01','1.5','1.99'])); c=list(map(Q,['1','-1.415','0.535'])); delta=Q(1,10000)
    upper=Q(0)
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            z=(x-y)**2/8; assert 0<=z<=1
            terms=[(-z)**k/Q(factorial(k)) for k in range(25)]
            fac=c[i]*c[j]*(x+y)/2
            upper+=max(fac*sum(terms[:-1]),fac*sum(terms))
    rect=2*delta*sum(map(abs,c))**2; norm=sum(x*x for x in c)/(2*delta)
    assert rect==Q(3481,2000000) and norm==Q(65769,4)
    assert upper<=-Q(6574900790285001305215099932947,1572864000000000000000000000000000)
    assert upper+rect<0
    print('Gaussian three-band: norm²=65769/4; rectangle error=3481/2000000; strict rational negativity PASS')
    print('PASS four exact endpoint enclosures and Gaussian witness; no floating-point decision')
if __name__=='__main__': main()
