"""Reproduce the scoped beta audit and finite regression tests for the revision.
No network, floating point, original coefficient recomputation or third-party modules.
"""
import csv
import io
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
OUT = ROOT / 'beta_scope.csv'


def test(cond, detail):
    if not cond:
        raise ValueError(detail)


def records(rel):
    with (BASE / rel).open(encoding='utf8', newline='') as stream:
        return list(csv.DictReader(stream))


def integrity():
    for line in (BASE / 'MANIFEST.sha256').read_text().splitlines():
        digest, fn = line.split('  ', 1)
        test(sha256((BASE / fn).read_bytes()).hexdigest() == digest, fn)
    test(sha256((BASE/'PROOF.md').read_bytes()).hexdigest() ==
         '59334354b17e11a1698cba7c8aa3a84167e9bba5dc0a93e373ab7a34eb436d79', 'baseline proof')
    s = (ROOT / 'Height634.lean').read_text()
    for word in ('sorry', 'admit', 'native_decide', 'unsafe', 'axiom '):
        test(word not in s, word)
    print('Baseline hashes and Lean source guard OK')


def grid(f):
    # Cells in the affine (p,q) frame. Edges are canonical unordered vertex pairs.
    sides = defaultdict(list)
    cells = set()
    for i in range(f):
        for j in range(f-i):
            u, v, w = (i,j), (i+1,j), (i,j+1)
            for kind, triple in [('U', (u,v,w)), ('D', ((i+1,j+1),v,w))]:
                if any(x+y > f for x,y in triple):
                    continue
                key = (i,j,kind)
                cells.add(key)
                for z in range(3):
                    edge = tuple(sorted((triple[z],triple[(z+1)%3])))
                    sides[edge].append(key)
    neighbors = defaultdict(set)
    seen = set()
    for ((x,y),(X,Y)), keys in sides.items():
        test(len(keys) in (1,2), 'grid side')
        if y == Y == 0:
            seen.update(keys)
        if x != X:  # p or q-p contacts only, no q contacts
            for key in keys:
                neighbors[key].update(keys)
    test(len(seen) == f, 'exterior starts')
    pending = list(seen)
    while pending:
        more = neighbors[pending.pop()] - seen
        seen.update(more)
        pending.extend(more)
    test(seen == cells and len(cells) == f*f, 'grid strips')


def caps(e, f):
    X,Y = e*e,f*f
    test(2*X < Y and 0 < e < f, (e,f))
    b, n = Y-X, 4*(3*Y-X)
    Wg = 2 + (n-Y)//(2*b)
    Wa = 1 + n//(2*b)
    J = 24 if 25*e <= 16*f else 27
    test(3*max(Wg,Wa)-3 <= J, ('caps',e,f))
    test(3*(Wg-1)-3 <= J-3, 'both')
    return (J,3*Wg-3,3*Wa-3)


def regression():
    test(12*16**2 < 5*25**2 and 14*16**2 < 6*25**2, 'narrow')
    # The 27 cap may not be replaced by 24 everywhere using either budget alone.
    test(caps(7,10) == (27,27,27), 'large branch')
    test(caps(16,25)[0] == 24, 'shared endpoint')
    # Erasing the grid from the hypothesis while keeping two exceptions
    # can no longer prove the narrow cap at (5,8).
    test(3*(2+4*(3*64-25)//(2*(64-25)))-3 > 24, 'missing reservation')
    for f in range(2, 21):
        grid(f)
        for e in range(1,f):
            if gcd(e,f) != 1:
                continue
            a,b,c = e*f, f*f-e*e, f*f
            u = -e*pow(f,-1,b) % b
            test((u*u-1)%b == (f+e*u)%b == (e+f*u)%b == 0, 'tile closure')
            for m in range(-5,6):
                t = pow(u,m,b)
                test((t*f - (f if m%2 == 0 else -e))%b == 0, 'type A')
                test((t*e - (e if m%2 == 0 else -f))%b == 0, 'type B')
            for x in range(-3,4):
                for y in range(-3,4):
                    A,B = f*x-e*y, f*y-e*x
                    D,G = f*x,f*y
                    test((D*b,G*b,f*D-e*G) == (f*(f*A+e*B),f*(e*A+f*B),f*A),
                         'length coefficients')
                    test(all(z%b == 0 for z in
                             (f*A+e*B, f*B+e*(D+u*G), f*(D+u*G)+e*u*A)),
                         'three branch positions')
            for shift in [0] + [f*c-j*a for j in range(e+1)]:
                # 2 cos beta = e(3f²-e²)/f³
                test(0 <= shift <= f*c and
                     (shift+f*c)*e*(3*c-e*e) > f*a*f**3, 'grid location')
            # Every putative count of b sides in a cover of k*c is h*f.
            for k in range(1,f):
                for h in range(1,k*c//(f*b)+1):
                    rem = k*c-h*f*b
                    test(all((rem-z*c)%a for z in range(rem//c+1)), 'short c cover')
            if 2*e*e < f*f:
                caps(e,f)
    for L in range(3,27):
        for I in range(1,L+3):
            for start in range(L):
                mins = [(start-t*I)%L for t in range(L)]
                test(2*sum(mins) >= L*(L-gcd(L,I)), 'cyclic minimum')
    for length in range(85):
        for r in range(3):
            met = sum(int(3*j < r+length and r < 3*j+3) for j in range(-1,33))
            test(met <= 1+(length+2)//3, 'open gaps')
    print('Regression checks OK: grid strips, modular balance, short c covers, current, hull, caps')


def scope():
    source = records('data/without_prior_verdict.csv')
    known = records('data/known.csv')
    other = records('data/other_beta_pairs.csv')
    test(len(known) == 1 and int(known[0]['N']) == 668, 'credit')
    main = {int(z['N']): (int(z['e']), int(z['f'])) for z in source}
    test(len(main) == len(source) == 677 and 668 not in main, '677')
    test(Counter(z['sector'] for z in source) == {'4p':211,'12p':71,'other':395}, 'sectors')
    variants = {int(z['N']): (int(z['previous_e']),int(z['previous_f'])) for z in other}
    test(len(variants) == len(other) == 28 and set(variants) <= set(main), 'other pairs')
    intervals = json.loads((BASE/'certificates/certificado.json').read_text())
    stored = set()
    groups = Counter()
    for row in records('certificates/representaciones.csv'):
        n = int(row['N'])
        if n not in main:
            continue
        name = row['fila']
        groups[name,int(row['t'])] += 1
        if name == 'beta':
            stored.add((n,int(row['u']),int(row['v']),int(row['t'])))
    test(groups == {('beta',2):1075,('theta',1):672,('theta',2):1053,
                    ('doble',1):631,('doble',2):1008,('W',2):198}, groups)
    # A fresh exact scan limited to the 677 counts, all primitive beta pairs,
    # both possible scales and the new dependency split. No reliance on old reasons.
    found = set()
    rows = []
    route = Counter()
    needing = defaultdict(set)
    for n,(e0,f0) in sorted(main.items()):
        d = n//4
        test(4*d == n and all(d%(k*k) for k in range(2,isqrt(d)+1)), 'scales')
        test(4*(3*f0*f0-e0*e0) == n and e0*(e0+f0)>f0*f0 and 2*e0*e0 < f0*f0, n)
        for scale in (1,2):
            C = n//(scale*scale)
            for f in range(2,isqrt(C//2)+1):  # 3f²-e² > 2f²
                E = 3*f*f-C
                if E <= 0:
                    continue
                e = isqrt(E)
                if e*e != E or e>=f or gcd(e,f) != 1:
                    continue
                test(scale == 2, 'unexpected scale one')
                found.add((n,e,f,scale))
                tag = 'main' if (e,f) == (e0,f0) else 'alternative'
                compare = int((e,f) == variants.get(n))
                J = g = a = cert = ''
                if 3*e < f:
                    k = 'band'
                else:
                    test(e*(e+f)>f*f and (2*(f*f-e*e))%f != 0, 'height domain')
                    if 2*e*e>f*f:
                        k = 'G1'
                    else:
                        J,g,a = caps(e,f)
                        k = 'G2-'+str(J)
                        available = [i for i,(lo,hi,j,_) in enumerate(intervals,1)
                                     if lo*f<=10000*e<=hi*f and J<=j]
                        test(len(available)>0, 'missing certificate interval')
                        cert = available[0]
                test(not compare or (k == 'band' and tag == 'alternative'), 'overlap')
                rows.append([n,e,f,tag,k,J,g,a,cert,compare])
                route[k] += 1
                needing[k].add(n)
    test(found == stored and len(found) == 1075, 'all beta rows')
    test(route == {'G2-24':398,'G2-27':312,'G1':176,'band':189}, route)
    test(len(needing['G1']) == 168, 'G1 counts')
    test(len(needing['G2-24'] | needing['G2-27']) == 677, 'G2 counts')
    test(sum(z[3]=='main' for z in rows)==677 and sum(z[-1] for z in rows)==28, 'coverage')
    test(Counter(z[4] for z in rows if z[3]=='main') == {'G2-24':398,'G2-27':279}, 'main caps')
    ratios = [Fraction(e,f) for e,f in main.values()]
    test((min(ratios),max(ratios)) == (Fraction(89,144),Fraction(143,218)), 'range')
    buf = io.StringIO()
    writer = csv.writer(buf,lineterminator='\n')
    writer.writerow('N e f pair route J grid_bound apex_bound certificate_row previous_different_pair'.split())
    writer.writerows(sorted(rows))
    data = buf.getvalue().encode()
    if '--emit' in sys.argv:
        OUT.write_bytes(data)
    test(OUT.read_bytes() == data, 'beta_scope.csv mismatch')
    print('677 counts, 4637 stored representations, 1075 beta rows independently recovered')
    print('398 narrow, 312 wide, 176 G1 in 168 counts, 189 band, including 28 other-pair records')
    print('Conditional scope only. The signed polynomial trace is unchanged.')


if __name__ == '__main__':
    integrity()
    regression()
    scope()
