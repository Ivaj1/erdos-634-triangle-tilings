"""Reproduce el filtro de beta a escala dos y contrasta todas las filas.
Python 3.10+ sin paquetes adicionales. No decide los casos que sobreviven.
"""
from pathlib import Path
from math import gcd,isqrt
from collections import Counter
import csv,sys
BASE=Path(__file__).resolve().parent
LIMIT=10**6

def need(ok,msg):
    if not ok: raise ValueError(msg)
def square(q):return q>=0 and isqrt(q)**2==q
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def divisors(n):
    low=[j for j in range(1,isqrt(n)+1) if n%j==0]
    return low+[n//j for j in reversed(low) if j*j!=n]
def classical(n):
    return any(n%d==0 and square(n//d) for d in [3,6]) or any(
        square(n-i*i) for i in range(isqrt(n)+1))

def shapes(n):
    """Genera las 13 filas. Las escalas son enteras. No se usan supuestos de colocación."""
    ds=divisors(n)
    for t in (d for d in ds if n%(d*d)==0):
        C=n//(t*t)
        for k,row in [(2,'W'),(3,'beta')]:
            for f in range(2,isqrt(C//(k-1))+1):
                if square(k*f*f-C):
                    e=isqrt(k*f*f-C)
                    if 0<e<f and gcd(e,f)==1: yield row,e,f,t
        for x in divisors(C):
            y=C//x
            if x<y and (x+y)%2==0:
                e,f=(y-x)//2,(y+x)//2
                if gcd(e,f)==1:
                    yield 'theta',e,f,t
                    if f<2*e:yield 'doble',e,f,t
            for typ,v,q in [('alfa',y-x,y-2*x),('QP',y-x,2*y-3*x)]:
                if square(v) and square(q):
                    e,f=isqrt(q),isqrt(v)
                    if 0<e<f and gcd(e,f)==1:yield typ,e,f,t
            # Todas las órdenes de los dos factores, y ambas normas en E.
            cand=[('E120',x,y),('F1',y-x,x),('I120',y-2*x,x),('F4',y-x,2*x-y)]
            if (x+y)%3==0:cand.append(('F2',(2*y-x)//3,(2*x-y)//3))
            if y%3==0:cand.append(('F3',2*x-y//3,y//3-x))
            for typ,a,b in cand:
                if min(a,b)>0 and gcd(a,b)==1:
                    if square(a*a+a*b+b*b):yield typ,a,b,t
                    if typ=='E120' and square(a*a-a*b+b*b):yield 'E60',a,b,t

def quartic(e,f):
    return 4*e**4-11*e**2*f*f+4*f**4-f*(2*f*f-e*e)
def reason(shape):
    row,e,f,t=shape
    if row=='W' and t==2 and (e,f)!=(1,2):return 'W2'
    if row in ('theta','doble') and t<=2:return 'T2'
    if row=='beta' and t==2:
        if 3*e<f:return 'banda'
        if quartic(e,f)<=0:return 'cuartica'
        if e*e+e*f>f*f:return 'altura'
    return 'sin_descartar'
def origins():
    out={}
    for f in range(2,isqrt(LIMIT//8)+1):
        for e in range(1,f):
            n=4*(3*f*f-e*e)
            if (n<=LIMIT and gcd(e,f)==1 and quartic(e,f)>0 and
                e*e+e*f>f*f):
                out.setdefault(n,[]).append((e,f))
    return out
def table(file,rows):
    if '--emit' in sys.argv:
        with (BASE/file).open('w',newline='',encoding='utf-8') as f:
            csv.writer(f).writerows(rows)
    else:
        with (BASE/file).open(encoding='utf-8') as f:
            data=list(csv.reader(f))
        need(data==[list(map(str,row)) for row in rows],file+' alterado')
def main():
    need(('alfa',1,2,1) in set(shapes(21)) and ('alfa',1,2,1) not in set(shapes(45)),'alfa')
    a=origins()
    labels=Counter()
    primes=[]
    detail=[['N','fila','u','v','t','motivo']]
    results=[['N','nuevas_parejas','restantes_antes','restantes_despues','veredicto']]
    for n,candidates in sorted(a.items()):
        s=sorted(set(shapes(n)))
        need([(e,f) for row,e,f,t in s if reason((row,e,f,t))=='altura']==candidates,'candidatos')
        reasons=[reason(x) for x in s]
        for x,r in zip(s,reasons):detail.append([n,*x,r])
        post=reasons.count('sin_descartar')
        label='clasico' if classical(n) else 'otra_opcion' if post else 'excluido'
        results.append([n,len(candidates),post+len(candidates),post,label])
        labels[label]+=1
        if prime(n//4):
            need(label=='excluido' and n//4%12==11 and len(candidates)==1,'4p')
            e,f=candidates[0]
            primes.append((n,n//4,e,f,quartic(e,f),e*e+e*f-f*f))
    # Segundo recuento en sentido inverso. Se recorren TODOS los p candidatos.
    back=[];remaining=[]
    for p in range(23,LIMIT//4+1,12):
        if not prime(p):continue
        pairs=[]
        for f in range(isqrt(p//3)+1,isqrt(p//2)+1):
            t=3*f*f-p
            if square(t) and t<f*f:pairs.append((isqrt(t),f))
        need(len(pairs)==1,('plegado',p))
        e,f=pairs[0]
        if 3*e>f and quartic(e,f)>0:
            (back if e*e+e*f>f*f else remaining).append(4*p)
    need(back==[r[0] for r in primes],'dos listas diferentes')
    need(len(primes)==212 and len(remaining)==1488,'4p anteriores')
    # Controles de escala, familias y casos ajenos al teorema.
    need(('beta',1,2,2) in set(shapes(44)) and reason(('beta',1,2,2))=='sin_descartar','44')
    need(reason(('W',1,2,2))=='sin_descartar','28')
    need(('F2',3,5,74) in set(shapes(783068)) and ('F2',5,3,74) in set(shapes(783068)),'F2')
    need(('beta',23,42,2) in set(shapes(19052)) and reason(('beta',23,42,2))=='sin_descartar','opción')
    need({x for x in shapes(6859) if reason(x)=='sin_descartar'}==
         {('theta',9,10,19),('doble',9,10,19)},'6859')
    need(all(4*p in back for p in (1619,2339,18143,32831)),'ejemplos')
    table('cuatro_p.csv',[['N','p','e','f','margen_cuartica','margen_altura']]+primes)
    table('numeros.csv',results)
    table('representaciones.csv',detail)
    print("Hasta",LIMIT,"parejas",sum(map(len,a.values())),"N distintos",len(a))
    print("Conteo conservador",dict(labels),"representaciones",len(detail)-1)
    print("4p. Anterior",len(back)+len(remaining),"excluidos",len(back),"restantes",len(remaining))
    print("Diez primeros 4p:",back[:10])
    print("Diez primeros N excluidos:",[r[0] for r in results[1:] if r[-1]=='excluido'][:10])
    print("Controles 28, 44, 783068, 19052 y 6859 correctos.")
if __name__=='__main__':main()
