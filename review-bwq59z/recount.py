"""Audit the beta ledger by generating counts from primitive pairs and all scales.
Ivaj, AI-assisted. No imports from the scope generator or earlier enumerators.
"""
import csv
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def require(condition, label):
    if not condition:
        raise ValueError(label)


def rows(path):
    with path.open(encoding='utf-8', newline='') as fp:
        return list(csv.DictReader(fp))


def main():
    original = rows(BASE/'data/without_prior_verdict.csv')
    primary = {int(r['N']):(int(r['e']),int(r['f'])) for r in original}
    require(len(primary)==len(original)==677 and 668 not in primary, 'sample')
    upper = max(primary)
    got = set()
    # 3 f^2 - e^2 > 2 f^2 bounds f without knowing N/4 is squarefree.
    for f in range(2, isqrt(upper//2)+1):
        for e in range(1,f):
            if gcd(e,f)!=1:
                continue
            p = 3*f*f-e*e
            for scale in range(1,isqrt(upper//p)+1):
                n = p*scale**2
                if n in primary:
                    got.add((n,e,f,scale))
    reps = [r for r in rows(BASE/'certificates/representaciones.csv') if int(r['N']) in primary]
    types = Counter(r['fila'] for r in reps)
    require(types=={'W':198, 'beta':1075, 'doble':1639, 'theta':1725}, 'families')
    require({(int(r['N']),int(r['u']),int(r['v']),int(r['t'])) for r in reps
             if r['fila']=='beta'}==got, 'stored beta rows')
    data = rows(HERE/'beta_scope.csv')
    require(len(got)==len(data)==1075, 'number of rows')
    intervals = json.loads((BASE/'certificates/certificado.json').read_text())
    related = {(int(r['N']),int(r['previous_e']),int(r['previous_f']))
               for r in rows(BASE/'data/other_beta_pairs.csv')}
    tally, seen, main_seen, high = Counter(), set(), set(), set()
    for row in data:
        n,e,f = (int(row[h]) for h in ('N','e','f'))
        got.remove((n,e,f,2))
        tag = 'main' if (e,f)==primary[n] else 'alternative'
        if tag=='main':
            main_seen.add(n)
        if 3*e < f:
            method = 'band'
        elif 2*e*e > f*f:
            method = 'G1'
            high.add(n)
        else:
            require(2*e*e < f*f and e*(e+f) > f*f,'ratio')
            j = 24 if 25*e <= 16*f else 27
            method = 'G2-'+str(j)
            lo,hi,bound,_ = intervals[int(row['certificate_row'])-1]
            require(lo*f<=10000*e<=hi*f and j<=bound,'interval')
            divisor = 2*(f*f-e*e)
            # Largest nonnegative multiple of 3 that each proof allows.
            grid = 3+3*((n-f*f)//divisor)
            apex = 3*(n//divisor)
            require(max(grid,apex)<=j and (grid,apex,j)==tuple(int(row[h]) for h in
                    ('grid_bound','apex_bound','J')), 'caps')
        require((tag,method)==(row['pair'],row['route']),'dependency')
        if tag=='main':
            require(method.startswith('G2-'),'main pair')
        if not method.startswith('G2-'):
            require(all(not row[k] for k in ('grid_bound','apex_bound','J','certificate_row')),'unused fields')
        if row['previous_different_pair']=='1':
            require(method=='band' and tag=='alternative','old registry')
            seen.add((n,e,f))
        else:
            require(row['previous_different_pair']=='0','flag')
        tally[tag,method]+=1
    require(not got and main_seen==set(primary) and seen==related and len(seen)==28,'coverage')
    print(len(primary),'counts,',len(reps),'representations,',len(data),'beta rows, all scale two')
    for key in sorted(tally):
        print(*key,tally[key])
    print('G1 count values:',len(high),'previous different pairs:',len(seen))
    print('Arithmetic and dependency labels only. No geometric premise is tested.')


if __name__ == '__main__':
    main()
