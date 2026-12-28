"""Erdos 634. Certificados exactos de signos, en orden de grado ascendente."""
from pathlib import Path
import json, csv
BASE = Path(__file__).resolve().parent

def need(ok,msg):
    if not ok: raise ValueError(msg)


def trim(a):
    while len(a)>1 and not a[-1]: a.pop()
    return tuple(a)

def add(*a):
    return trim([sum(p[i] for p in a if i<len(p)) for i in range(max(map(len,a)))])
def mul(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return trim(v)

def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))

one,X,D=(1,), (0,1), (1,0,-2)
gamma=(-1,1,1)
def strip(p):
    t=0
    while len(p)>2:
        a=list(p)
        q=[0]*(len(p)-2)
        for k in range(len(p)-3,-1,-1):
            q[k]=s=a[k+2]
            a[k+2]=0
            a[k+1]-=s
            a[k]+=s
        if a[0] or a[1]: break
        t+=1
        p=tuple(q)
    return p,t
def mobius(p,l,u,d):
    # (d(1+z))^n p((l+uz)/(d(1+z))) in Horner form
    h=(p[-1],)
    q=one
    for v in reversed(p[:-1]):
        q=mul(q,(d,d))
        h=add(mul(h,(l,u)),mul(q,(v,)))
    need(len(h)==len(p),"grado reducido en la transformación")
    return h

def polys(code,m):
    U=[(0,),one]
    V=[(0,),(0,)]
    for k in range(1,m+2):
        U.append(sub(mul(X,U[k]),U[k-1]))
        V.append(add(mul(X,V[k]),neg(V[k-1]),(code[k] if k<len(code) else 0,)))
    for j in range(1,m+1):
        for name,g in [('c',one),('a',X),('b',(1,0,-1))]:
            h=mul(g,U[j])
            w={'c':V[j], 'a':add(V[j+1],V[j-1]), 'b':neg(add(V[j+2],V[j],V[j-2] if j>1 else neg(V[1])))}[name]
            yield j,name,h,add(mul((-1,2),h),mul(D,w)),sub(mul((2,-2),h),mul(D,w))
phi23=(1,-6,-15,35,35,-56,-28,36,9,-10,-1,1)
phi18=(-3,0,9,0,-6,0,1)
def div(p,f):
    a=list(p);q=[0]*(len(p)-len(f)+1)
    for k in range(len(q)-1,-1,-1):
        q[k]=s=a[k+len(f)-1]
        for j,h in enumerate(f): a[k+j]-=s*h
    if not any(a):return trim(q)
    return None

def verify(records,trace=False,only=None):
    """Cada fila cubre un intervalo cerrado salvo la restricción x²+x>1."""
    ends=[6180,6400,6550,6660,6693,6740,7080]
    need(len(records)==6, "intervalos incompletos")
    need(6180**2+6180*10000<10**8 and 2*7080**2>10**8,"extremos")
    need(12*6400**2 < 5*10**8, "reserva de la cuadrícula")
    rows=[]
    for i,(l,u,m,signed) in enumerate(records):
        if only is not None and only!=i: continue
        need((l,u)==tuple(ends[i:i+2]) and m==(24 if not i else 27),"cobertura")
        code=[0]*(m+2)
        for k in signed:
            need(type(k)==int and 0<abs(k)<len(code) and not code[abs(k)],"índice")
            code[abs(k)]=1 if k>0 else -1
        need(code[1]==1,"normalización")
        for j,t,*ps in polys(code,m):
            root=phi23 if (i,j)==(4,23) else phi18 if (i,j)==(5,18) else None
            if root:
                # Los divisores comunes son mónicos. Toda raíz racional es entera.
                ps=[div(p,root) for p in ps]
                need(all(ps),"divisor común incorrecto")
            signs=[]
            for name,p in zip(('den','inf','sup'),ps):
                need(p!=(0,),"polinomio nulo")
                q,s=strip(p)
                a=mobius(q,l,u,10000)
                sgn=1 if min(a)>0 else -1 if max(a)<0 else 0
                need(sgn!=0, f"signo sin certificar {i} {j} {t} {name}")
                signs.append(sgn)
                rows.append([i+1,j,t,name,(len(root)-1 if root else 0),s,len(q)-1,sgn,
                             min(map(abs,a)),max(map(abs,a))])
            need(len(set(signs))==1, f"signos incompatibles {i} {j} {t}")
    if only is not None: return rows
    need(len(rows)==1431,"cobertura de triples")
    if trace:
        path=BASE/'signos.csv'
        with path.open('w',newline='',encoding='utf-8') as f:
            w=csv.writer(f)
            w.writerow('intervalo j lado prueba grado_factor_comun orden_dorado grado_reducido signo min_abs max_abs'.split())
            w.writerows(rows)
    return rows

def controls(records):
    import copy
    rejected=0
    for i in range(len(records)):
        for mode in ('coverage','missing','altered'):
            x=copy.deepcopy(records)
            if mode=='coverage': x[i][2]-=1
            if mode=='missing': x[i][3].clear()
            if mode=='altered': x[i][3][-1]*=-1
            try: verify(x,only=i)
            except ValueError: rejected+=1
            else: raise ValueError(f'control aceptado: {mode} en banda {i+1}')
    return rejected
if __name__=='__main__':
    import sys
    records=json.loads((BASE/'certificado.json').read_text(encoding="utf-8"))
    rows=verify(records,'--emit' in sys.argv)
    print("Bandas 6. Combinaciones 477. Polinomios 1431. Signos correctos.")
    print("Controles alterados rechazados:",controls(records))
