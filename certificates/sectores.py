"""Residuos de las 13 filas. Verificación separada de 12p y de 4d con d ≡ 3 mod 8.
Ejecutar desde el directorio extraído. Solo biblioteca estándar de Python.
"""
from itertools import product
from collections import defaultdict
from casos import BASE,LIMIT,prime,need,square,isqrt,shapes,reason,quartic,table
import csv

def modular():
    R=defaultdict(set)
    for x,y in product(range(8),repeat=2):
        if not (x%2 or y%2):continue
        b=y*y-x*x; Q=b+y*y;P=Q+y*y
        for k,d in zip('W beta theta doble alfa QP'.split(),(Q,P,b,b,b*Q,Q*P)):
            R[k].add(d%8)
        if (x*x+x*y+y*y)%8 in (0,1,4):
            for k,d in zip('E120 F1 I120 F2 F3 F4'.split(),
                  (x*y,y*(x+y),y*(x+2*y),(2*x+y)*(x+2*y),3*(x+y)*(x+2*y),(x+y)*(2*x+y))):
                R[k].add(d%8)
        if (x*x-x*y+y*y)%8 in (0,1,4):R['E60'].add(x*y%8)
    need(len(R)==13 and all(4 not in r for r in R.values()),'residuo 4')
    need({k for k in R if 3 in R[k]}=={'beta','theta','doble','F3'},'residuo 3')
    out=[['fila','residuos_posibles_mod_8']]+[[k,' '.join(map(str,sorted(v)))] for k,v in sorted(R.items())]
    table('residuos.csv',out)
    print("Las 13 filas omiten el residuo 4. Solo beta, theta, doble y F3 admiten el 3.")

def twelves():
    n=prev=0;removed=[]
    for p in range(13,LIMIT//12+1,2):
        if not prime(p):continue
        raw=set(shapes(12*p))
        need(all(t==2 and k in ('W','theta','doble','beta') and
                 (k=='beta' or reason((k,e,f,t))!='sin_descartar')
                 for k,e,f,t in raw),('formas 12p',p))
        pairs={(e,f) for k,e,f,t in raw if k=='beta'}
        # Otra enumeración mediante la ecuación de norma positiva p=f²−3h².
        hlim=isqrt((p-1)//6)
        folded={(3*h,isqrt(p+3*h*h)) for h in range(1,hlim+1) if square(p+3*h*h)}
        need(pairs==folded and len(pairs)==int(p%12==1),('norma',p))
        if not pairs:continue
        n+=1
        e,f=pairs.pop()
        if 3*e>f and quartic(e,f)>0:
            prev+=1
            if e*e+e*f>f*f:removed.append([12*p,p,e,f,quartic(e,f),e*e+e*f-f*f])
    table('doce_p.csv',[['N','p','e','f','margen_cuartica','margen_altura']]+removed)
    with (BASE/'numeros.csv').open(encoding='utf-8') as file:
        data=list(csv.DictReader(file))
    comp=[int(r['N']) for r in data if int(r['N'])%12==0 and prime(int(r['N'])//12)]
    need(comp==[r[0] for r in removed] and all(r['veredicto']=='excluido'
         for r in data if int(r['N']) in comp),'12p vs censo')
    need((n,prev,len(removed))==(2005,620,71),'12p totales')
    print("12p. Con pareja",n,"banda y cuártica",prev,"excluidos adicionales",len(removed),
          "restantes",prev-len(removed))

if __name__=='__main__':
    modular()
    twelves()
