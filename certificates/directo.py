"""Segundo censo, por parametrización directa y comparación de todos los testigos."""
import csv
from math import gcd,isqrt
from pathlib import Path
from collections import defaultdict
home=Path(__file__).resolve().parent
def check(t):
    if not t: raise ValueError("Discrepancia en el segundo censo")

def read(p):
    with (home/p).open(encoding="utf-8") as f:return list(csv.reader(f))[1:]
def review():
    raw=read("numeros.csv")
    wanted={int(r[0]) for r in raw}
    got={n:set() for n in wanted}
    limit=10**6
    # Factorizaciones de los N consultados y todos sus divisores cuadrados.
    scales=defaultdict(list)
    classic=set()
    for n in wanted:
        tail=n; fac={};p=2
        while p*p<=tail:
            while tail%p==0:
                fac[p]=fac.get(p,0)+1;tail//=p
            p+=1
        if tail>1:fac[tail]=1
        odd={p for p,t in fac.items() if t%2}
        if odd in ({3},{2,3}) or all(p%4!=3 for p in odd):classic.add(n)
        T=[1]
        for p,t in fac.items():
            T=[k*p**d for k in T for d in range(1+t//2)]
        for t in T:scales[n//(t*t)].append((n,t))
    def hit(C,row,x,y):
        for n,t in scales.get(C,()):
            got[n].add((row,x,y,t))
    # Grupo 1, salvo f²-e² aislado.
    origins=set()
    for v in range(2,1001):
        for u in range(1,v):
            if gcd(u,v)!=1:continue
            B=v*v-u*u;Q=B+v*v;P=Q+v*v
            for c,row in [(Q,'W'),(P,'beta'),(B*Q,'alfa'),(P*Q,'QP')]:
                if c<=limit:hit(c,row,u,v)
            # forma expandida alternativa del predicado de Paliy
            A=4*B*B-3*u*u*v*v
            if 4*P<=limit and u*v>B and A>v*Q:origins.add(4*P)
    check(origins==wanted)
    for C in scales:
        for d in range(1,isqrt(C)+1):
            L,q=divmod(C,d)
            if q or d>=L or (d+L)%2:continue
            v=(L+d)//2;u=v-d
            if gcd(u,v)>1:continue
            hit(C,'theta',u,v)
            if v<2*u:hit(C,'doble',u,v)
    # Norma positiva primitiva con a>b. La negativa se obtiene por suma.
    hit(1,'E60',1,1)
    for u in range(2,183):
        for v in range(1,u):
            if gcd(u,v)>1:continue
            k=gcd(u-v,3)
            A=(u*u-v*v)//k; B=v*(2*u+v)//k
            if A<=B or A*B>limit:continue
            check(gcd(A,B)==1 and (u*u+u*v+v*v)**2==k*k*(A*A+A*B+B*B))
            for a,b in [(A,B),(B,A)]:
                hit(a*b,'E120',a,b)
                hit((a+b)*b,'E60',a+b,b);hit((a+b)*b,'E60',b,a+b)
                for c,row in [(b*(a+b),'F1'),(b*(a+2*b),'I120'),
                      ((2*a+b)*(a+2*b),'F2'),(3*(a+b)*(a+2*b),'F3'),
                      ((a+b)*(2*a+b),'F4')]:
                    hit(c,row,a,b)
    want=defaultdict(set)
    for n,k,u,v,t,_ in read("representaciones.csv"):
        want[int(n)].add((k,int(u),int(v),int(t)))
    check(set(want)==wanted)
    for line in raw:
        n=int(line[0]);check(got[n]==want[n])
        def survives(x):
            k,u,v,t=x
            if k=='W' and t==2:return 2*u==v
            if k in ['theta','doble']:return t>2
            if k=='beta' and t==2:return v<=3*u and v*v>u*(u+v)
            return True
        status='clasico' if n in classic else 'otra_opcion' if any(map(survives,got[n])) else 'excluido'
        check(line[-1]==status)
    print("Censo directo:",len(got),"números y",sum(map(len,got.values())),"representaciones, sin discrepancias.")
if __name__=="__main__": review()
