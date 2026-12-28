"""Independent narrow audit of the 677 numbers and local proof identities.
Uses integers only. No arithmetic certificate generation, no tiling search.
"""
import csv
import io
import sys
from collections import Counter
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path

R = Path(__file__).resolve().parent
A = R.parent


def require(ok, data):
    if not ok:
        raise AssertionError(data)


def read(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def previous():
    files = 0
    for folder in (A, A/'review-bwq59z'):
        for line in (folder/'MANIFEST.sha256').read_text().splitlines():
            digest, name = line.split('  ',1)
            require(sha256((folder/name).read_bytes()).hexdigest()==digest,name)
            files += 1
    print('Public baseline and direction note verified against both manifests:', files, 'files.')


def factors(n):
    for x in range(1,isqrt(n)+1):
        if n%x == 0:
            yield x,n//x
            if x*x != n:
                yield n//x,x


def square(v):
    return v>=0 and isqrt(v)**2==v


def rows(C):
    for name, k in [('W',2),('beta',3)]:
        for f in range(2,isqrt(C//(k-1))+1):
            a = k*f*f-C
            if 0 < a < f*f and square(a) and gcd(isqrt(a),f)==1:
                yield name,isqrt(a),f
    for x,y in factors(C):
        if x<y and (x+y)%2==0:
            e,f=(y-x)//2,(x+y)//2
            if gcd(e,f)==1:
                yield 'theta',e,f
                if f<2*e:
                    yield 'doble',e,f
        if x<y and square(y-x):
            f=isqrt(y-x)
            for name,e2 in [('alpha',y-2*x),('scalene',2*y-3*x)]:
                if 0<e2<f*f and square(e2) and gcd(isqrt(e2),f)==1:
                    yield name,isqrt(e2),f
        shape=[('E60',x,y,-1),('E120',x,y,1),
               ('F1',y-x,x,1),('I120',y-2*x,x,1),('F4',x-y,2*y-x,1)]
        if (2*y-x)%3==0 and (2*x-y)%3==0:
            shape += [('F2',(2*y-x)//3,(2*x-y)//3,1)]
        if x%3==0:
            shape += [('F3',2*y-x//3,x//3-y,1)]
        for name,u,v,epsilon in shape:
            if min(u,v)>0 and gcd(u,v)==1 and square(u*u+epsilon*u*v+v*v):
                yield name,u,v


def reason(name,e,f,t):
    if name=='theta':
        require(t*e<2*f,name)
        return 'theta_base'
    if name=='doble':
        require(f<2*e and (t-1)*(f-e)<e,name)
        return 'double_leg'
    if name=='W' and t==2:
        require(2*e != f,name)
        return 'W_2e_low' if 2*e<f else 'W_2e_high'
    if name=='beta' and t==2:
        if 3*e<f:
            return 'beta_length' if 4*e<f else 'beta_both_ends'
        require(e*e+e*f>f*f,('beta survives',e,f))
        if 2*e*e>f*f:
            return 'prefix_too_deep'
        require(2*e*e<f*f,'irrational endpoint')
        J=24 if 25*e<=16*f else 27
        require(3*((4*(3*f*f-e*e))//(2*(f*f-e*e)))<=J,'direction bound')
        return 'prefix_lemma_B_'+str(J)
    raise AssertionError(('unexpected arithmetic option',name,e,f,t))


def arithmetic_controls():
    # One admissible example of every parameter form, including forms absent
    # from the file. Coefficients are hard coded from the forward equations.
    # 3,5: b=16,Q=41,P=66; norm+ uses 3,5,7 and norm- uses 3,8,7.
    gallery=[('W',3,5,41),('beta',3,5,66),('theta',3,5,16),
             ('alpha',3,5,656),('scalene',3,5,2706),('doble',3,5,16),
             ('E60',3,8,24),('E120',3,5,15),('F1',3,5,40),
             ('I120',3,5,65),('F2',3,5,143),('F3',3,5,312),('F4',3,5,88)]
    for name,x,y,coeff in gallery:
        require((name,x,y) in set(rows(coeff)),('missed synthetic row',name))
    for par in [('W',1,2,2),('W',3,5,1),('beta',6,11,2),('beta',12,19,1),
                ('E120',3,5,2),('alpha',3,5,2)]:
        try:
            reason(*par)
        except AssertionError:
            continue
        raise AssertionError(('incorrect automatic exclusion',par))
    print('Inversion controls passed for all 13 families. Six unsupported exclusions rejected.')


def prime(x):
    return x>1 and all(x%p for p in range(2,isqrt(x)+1))


def cases():
    table=read(A/'data'/'without_prior_verdict.csv')
    target={int(z['N']):(int(z['e']),int(z['f'])) for z in table}
    require(len(target)==len(table)==677 and 668 not in target,'list')
    got={}
    count=Counter()
    for n,(e0,f0) in sorted(target.items()):
        d=n//4
        require(n==4*d and d>6 and all(d%(k*k) for k in range(2,isqrt(d)+1)),n)
        require(not any(square(n-x*x) for x in range(isqrt(n)+1)),n)
        require(all(n%k or not square(n//k) for k in [3,6]),n)
        for t in [1,2]:
            for name,e,f in rows(n//(t*t)):
                key=(n,name,t,e,f)
                require(key not in got,('duplicate',key))
                got[key]=reason(name,e,f,t)
                count[name,t]+=1
        require(got.get((n,'beta',2,e0,f0),'').startswith('prefix_lemma_B'),n)
    mains=Counter(24 if 25*e<=16*f else 27 for e,f in target.values())
    require(mains=={24:398,27:279},'principal pairs')
    def sector(n):
        if n%4==0 and prime(n//4):
            return '4p'
        if n%12==0 and prime(n//12):
            return '12p'
        return 'other'
    group=Counter(sector(n) for n in target)
    require(group=={'4p':211,'12p':71,'other':395},'sectors')
    require(all(sector(int(x['N']))==x['sector'] for x in table),'sector labels')
    require(len({n for (n,g,t,e,f),v in got.items() if v=='prefix_too_deep'})==168,
            'distinct counts at large ratios')
    print('Main pairs by J',sorted(mains.items()),'counts by sector',sorted(group.items()))
    # Comparison after independent construction and assignment of reasons.
    old={(int(z['N']),z['fila'],int(z['t']),int(z['u']),int(z['v']))
         for z in read(A/'certificates'/'representaciones.csv') if int(z['N']) in target}
    require(set(got)==old and len(got)==4637,('row discrepancy',len(set(got)^old)))
    hist=Counter(got.values())
    require(hist['beta_both_ends']==28 and hist['beta_length']==161,'lower beta')
    catalog={(int(z['N']),int(z['previous_e']),int(z['previous_f']))
             for z in read(A/'data'/'other_beta_pairs.csv')}
    require(catalog == {(n,e,f) for (n,g,t,e,f),v in got.items() if v=='beta_both_ends'},
            'exact catalog lower-band triples')
    require(hist['prefix_too_deep']==176 and hist['prefix_lemma_B_24']==398
            and hist['prefix_lemma_B_27']==312,'upper beta')
    print('All 677 counts outside the classical set. Independently obtained 4637 rows.')
    print('By family and scale',sorted(count.items()))
    print('By proof',sorted(hist.items()))
    buf=io.StringIO()
    writer=csv.writer(buf,lineterminator='\n')
    writer.writerow(['N','family','t','e','f','exclusion'])
    for key in sorted(got):
        writer.writerow((*key,got[key]))
    if '--emit' in sys.argv:
        (R/'scope.csv').write_bytes(buf.getvalue().encode())
    require(buf.getvalue().encode()==(R/'scope.csv').read_bytes(),'scope.csv')


def heron(x,y,z):
    # Arguments are squared sides.
    return 2*(x*y+y*z+z*x)-x*x-y*y-z*z


def areas():
    # Each identity has total degree at most 16 after squaring lengths.
    # A tensor grid of 17 distinct values per variable proves each identity.
    num=0
    for u in range(1,18):
        for v in range(1,18):
            a,b,c=u*v,v*v-u*u,v*v
            Q,P=b+c,b+2*c
            org=heron(a*a,b*b,c*c)
            for x,y,z,C in [(v*b,u*Q,v*c,Q),(v*c,v*c,u*P,P),(v*b,v*b,u*b,b),
                            (b*c,b*c,b*Q,b*Q),(c*c,c*Q,b*P,Q*P)]:
                require(heron(x*x,y*y,z*z)==C*C*org,(u,v,x,y,z,C))
                num+=1
            require(heron((u*b)**2,(u*b)**2,(v*b)**2)==
                    b*b*heron(u**4,b*b,(u*v)**2),('double',u,v))
            num+=1
            for eps in [-1,1]:
                h=u*u+v*v+eps*u*v
                norm=heron(u*u,v*v,h)
                shapes=[((u*v)**2,(u*v)**2,(u*v)**2,u*v)]
                if eps==1:
                    shapes.extend([((u*v)**2,v*v*h,(v*(u+v))**2,v*(u+v)),
                                   (v*v*h,v*v*h,(v*(u+2*v))**2,v*(u+2*v)),
                                   ((u*(u+2*v))**2,(v*(2*u+v))**2,h*h,(u+2*v)*(2*u+v)),
                                   (h*h,h*(u+2*v)**2,(3*v*(u+v))**2,3*(u+2*v)*(u+v)),
                                   (u*u*h,(v*(2*u+v))**2,h*(u+v)**2,(2*u+v)*(u+v))])
                for x,y,z,C in shapes:
                    require(heron(x,y,z)==C*C*norm,('norm',u,v,C))
                    num+=1
    require(num==13*17**2,num)
    print('All 13 squared area identities verified by exact degree-bounded interpolation.')


def angles():
    # Exact fan arithmetic in the free Z-basis (alpha,beta).
    for mult in (1,2):
        # mult=1 double angle, mult=2 first group.
        a=(1,0); b=(0,1); g=(2,mult-1); pi=(3,mult)
        def sub(base,*pieces):
            return tuple(base[i]-sum(p[i] for p in pieces) for i in [0,1])
        def fans(pair):
            x,y=pair
            return {(x-2*z,y-(mult-1)*z,z) for z in range(1+x//2)
                    if y>=(mult-1)*z}
        full=tuple(2*t for t in pi)
        require(not fans(sub(pi,g,g)),'two gamma')
        require(fans(sub(pi,b,g))=={(1,0,0)},'standard continuation')
        require(fans(sub(pi,g,a))=={(0,1,0)},'stop')
        require(fans(sub(pi,a,a))=={(1,mult,0)},'meeting')
        require(not fans(sub(full,g,g,a,b,g)),'reflected trap')
        if mult==1:
            continue
        require(not fans(sub(a,b)) and not fans(sub(b,a)),'irrational gap')
        require(fans(sub(pi,b,b))=={(3,0,0)},'reflection')
        for p in [b,g]:
            for q in [b,g]:
                require(fans(sub(full,b,b,p,q))=={(6-2*(p==g)-2*(q==g),0,0)},'paired')
        require(fans(sub(full,g,g,b))==fans(g),'mirror')
        require(fans(sub(full,g,g,g))=={(0,1,0)},'third gamma')
        require(not fans(sub(full,g,g,g,a)),'column')
        require(fans(sub(full,g,g,a,a))=={(0,2,0)},'two beta')
        require(fans(sub(full,g,b,b,b))=={(4,0,0)},'conflict C1')
        require(not fans(sub(full,g,b,b,b,g)),'first reverse')
        require(not fans(sub(full,g,b,b,pi)),'no straight sector')
    print('Fan arithmetic checked in both angle groups. No geometric inference from samples.')


if __name__=='__main__':
    previous()
    angles()
    areas()
    arithmetic_controls()
    cases()
