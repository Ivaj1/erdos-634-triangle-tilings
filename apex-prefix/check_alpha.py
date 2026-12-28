"""Targeted check of the sign correction in the alpha inverse.
It neither re-runs the arithmetic certificate nor searches for tilings.
"""
from math import isqrt, gcd
from check import A, read, require, square, factors, prime, rows


def alpha(C, corrected):
    for x,y in factors(C):
        if x>=y:
            continue
        z=y-x
        q=(y-2*x) if corrected else (2*x-y)
        if 0<q<z and square(q) and square(z) and gcd(isqrt(q),isqrt(z))==1:
            yield isqrt(q),isqrt(z)


def main():
    # The regression test is outside the archived sample.
    require((3,5) in set(alpha(656,True)) and (3,5) not in set(alpha(656,False)),
            'positive control')
    # A false positive for the old formula: x=5,y=9 => f=2, e=1.
    require((1,2) in set(alpha(45,False)) and (1,2) not in set(alpha(45,True)),
            'negative control')
    records=read(A/'certificates'/'numeros.csv')
    ns={int(z['N']) for z in records}
    require(len(records)==len(ns)==1109,'archived domain')
    old,corrected=set(),set()
    images=set()
    coeffs=set()
    # Enumerate every square divisor, independently of labels.
    for n in ns:
        for t in range(1,isqrt(n)+1):
            if n%(t*t):
                continue
            C=n//(t*t)
            coeffs.add(C)
            for e,f in alpha(C,False):
                old.add((n,e,f,t))
            for e,f in alpha(C,True):
                corrected.add((n,e,f,t))
            for family,e,f in rows(C):
                name={'alpha':'alfa','scalene':'QP'}.get(family,family)
                images.add((n,name,e,f,t))
    # Direct preimages of the alpha coefficient, an independent bound.
    # 0<e<f gives b >= 2f-1 and Q>f^2, so f^3 < bQ.
    direct=set()
    f=2
    while f**3 <= max(coeffs):
        for e in range(1,f):
            if gcd(e,f)!=1:
                continue
            b=f*f-e*e
            c=b*(b+f*f)
            if c in coeffs:
                direct.add((c,e,f))
        f+=1
    require(not direct and not old and not corrected,('alpha preimages',direct,old,corrected))
    stored=read(A/'certificates'/'representaciones.csv')
    archived={(int(r['N']),r['fila'],int(r['u']),int(r['v']),int(r['t'])) for r in stored}
    require(len(archived)==len(stored)==8893 and images==archived,
            ('mismatch after correction',len(archived^images)))
    print('Corrected inverse recovers (3,5) at C=656 and rejects (1,2) at C=45.')
    print('Old and corrected alpha sets empty on 1109 archived counts. Direct alpha scan agrees.')
    print('All 8893 archived representation keys agree with the corrected inversion.')
    # sectores.py also calls shapes at 12p for primes p>=13, 12p<=10^6.
    # For such primes the only t with t^2 dividing 12p are 1,2.
    # Factor pairs are obtained from 12 and 3, avoiding long trial scans.
    tested=0
    for p in range(13,10**6//12+1,2):
        if not prime(p):
            continue
        for m in [12,3]:
            for x in range(1,m+1):
                if m%x:
                    continue
                y=(m//x)*p
                z=y-x
                if not square(z):
                    continue
                for q in [2*x-y,y-2*x]:
                    require(not (0<q<z and square(q) and gcd(isqrt(q),isqrt(z))==1),
                            ('12p alpha input',p,m,x,y,q))
        tested+=1
    print('No alpha change on the auxiliary 12p domain either. Primes checked:',tested)


if __name__=='__main__':
    main()
