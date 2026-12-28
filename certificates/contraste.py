"""Revisión independiente sin importar el generador de signos.
Se usan U_j en forma cerrada, cocientes divididos y el binomio de Newton.
"""
import csv,json
from math import comb
from pathlib import Path
from functools import lru_cache

here=Path(__file__).resolve().parent
def check(t):
    if not t: raise ValueError('falló el segundo certificado')
def cut(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def linear(*terms):
    out=[0]*max(i+len(p) for c,i,p in terms)
    for c,i,p in terms:
        for j,t in enumerate(p):out[i+j]+=c*t
    return cut(out)
def step(j,side):
    a=[0]*j
    for i in range((j-1)//2+1):
        a[j-1-2*i]=(-1)**i*comb(j-1-i,i)
    if side=='b':return linear((1,0,a),(-1,2,a))
    return ([0]+a if side=='a' else a)
def image(p,eta):
    # Coeficientes de X^t en la base U, evaluados por los enteros eta
    b=[]
    for t in range(len(p)-1):
        b.append(sum((comb(t,h)-(comb(t,h-1) if h else 0))*eta.get(t+1-2*h,0)
                      for h in range(t//2+1)))
    # (p(X)-p(r))/(X-r), en la variable r
    return cut([sum(p[i]*b[i-1-k] for i in range(k+1,len(p)))
                for k in range(len(p)-1)] or [0])
def divide(p,q):
    # División por coeficientes crecientes. Los términos constantes son no nulos.
    if len(p)<len(q):return None
    r=p[:]; z=[]
    for i in range(len(p)-len(q)+1):
        y,m=divmod(r[i],q[0])
        if m:return None
        z.append(y)
        for j,w in enumerate(q):r[i+j]-=y*w
    return None if any(r) else z
@lru_cache(None)
def matrix(l,u,n):
    # Coef. de Z^k en (l+uZ)^i (10000(1+Z))^(n-i).
    return [[10000**(n-i)*sum(comb(i,h)*l**(i-h)*u**h*comb(n-i,k-h)
              for h in range(max(0,k-n+i),min(i,k)+1)) for i in range(n+1)]
              for k in range(n+1)]
def independent():
    bands=json.loads((here/'certificado.json').read_text())
    logs=list(csv.reader((here/'signos.csv').read_text().splitlines()))[1:]
    counter=0
    check([x[:3] for x in bands]==[[6180,6400,24],[6400,6550,27],[6550,6660,27],
           [6660,6693,27],[6693,6740,27],[6740,7080,27]])
    for i,(l,u,m,code) in enumerate(bands,1):
        eta={abs(x):1 if x>0 else -1 for x in code}
        check(eta[1]==1 and len(eta)==len(code))
        for j in range(1,m+1):
            for side in 'cab':
                v=step(j,side); w=image(v,eta)
                low=linear((1,0,w),(-2,2,w),(2,1,v),(-1,0,v))
                hi=linear((1,0,v),(-1,0,low))
                g={(5,23):[1,-6,-15,35,35,-56,-28,36,9,-10,-1,1],
                   (6,18):[-3,0,9,0,-6,0,1]}.get((i,j),[1])
                signs=set()
                for key,poly in zip(['den','inf','sup'],[v,low,hi]):
                    p=divide(poly,g)
                    check(p and any(p))
                    power=0
                    while True:
                        z=divide(p,[-1,1,1])
                        if z is None:break
                        p=z;power+=1
                    h=[sum(x*y for x,y in zip(row,p)) for row in matrix(l,u,len(p)-1)]
                    sign=1 if all(x>0 for x in h) else -1 if all(x<0 for x in h) else 0
                    check(sign)
                    signs.add(sign)
                    row=[i,j,side,key,len(g)-1,power,len(p)-1,sign,min(map(abs,h)),max(map(abs,h))]
                    check(logs[counter]==list(map(str,row)))
                    counter+=1
                check(len(signs)==1)
    check(counter==1431==len(logs))
    print("Cocientes divididos y binomios: 1431/1431 registros idénticos.")
if __name__=="__main__":independent()
