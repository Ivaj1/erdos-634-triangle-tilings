"""Coverage and scope audit for the height obstruction. Only the Python standard library."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import csv
import hashlib
import json
from math import gcd, isqrt
import subprocess
import sys

BASE = Path(__file__).resolve().parent
C = BASE / "certificates"
OUT = BASE / "data"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def manifest():
    names = set()
    for line in (BASE / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        path = (BASE / rel).resolve()
        require(path.is_relative_to(BASE) and rel not in names, rel)
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, rel)
        names.add(rel)
    for name in ["audit.py", "PROOF.md", "COUNTS.md", "REFERENCES.md",
                 "data/without_prior_verdict.csv", "certificates/certificado.json",
                 "certificates/signos.csv", "certificates/representaciones.csv"]:
        require(name in names, ("missing manifest entry", name))
    print("Manifest OK,", len(names), "files.")


def coverage():
    # Inspect the existing integer trace. This function does not recalculate its signs.
    intervals = json.loads((C / "certificado.json").read_text(encoding="utf-8"))
    scale = 10000
    ends = [6180, 6400, 6550, 6660, 6693, 6740, 7080]
    require(ends[0] * (ends[0] + scale) < scale**2 < 2 * ends[-1]**2, "endpoints")
    require(12 * ends[1]**2 < 5 * scale**2, "small-index interval")
    require(len(intervals) == 6, "cover size")
    expected = set()
    directed = set()
    for i, (left, right, J, eta) in enumerate(intervals, 1):
        require((left, right) == tuple(ends[i-1:i+1]), "uncovered interval")
        require(J == (24 if i == 1 else 27), "index cap")
        require(1 in eta and all(0 < abs(k) <= J+1 for k in eta)
                and len(eta) == len(set(map(abs, eta))), "functional")
        # Physical edge direction is eps*w^k. The three side lengths are positive.
        # Both signs of k and both values of eps must map to recorded tests.
        for k in range(-J, J+1):
            if k == 0:
                continue
            for eps in (-1, 1):
                for side in "cab":
                    j = abs(k)
                    directed.add((i, k, eps, side))
                    for member in ("den", "inf", "sup"):
                        expected.add((i, j, side, member))
    rows = read_csv(C / "signos.csv")
    seen = set()
    signs = defaultdict(set)
    removals = Counter()
    for row in rows:
        i, j = int(row["intervalo"]), int(row["j"])
        k = (i, j, row["lado"], row["prueba"])
        require(k not in seen, ("duplicate", k))
        seen.add(k)
        s = int(row["signo"])
        require(s in (-1, 1) and 0 < int(row["min_abs"]) <= int(row["max_abs"]), k)
        signs[k[:3]].add(s)
        g = int(row["grado_factor_comun"])
        require(g == {(5, 23): 11, (6, 18): 6}.get((i, j), 0), k)
        if g:
            removals[g] += 1
    require(seen == expected and len(seen) == 1431, "incomplete trace")
    require(len(signs) == 477 and all(len(s) == 1 for s in signs.values()), "triples")
    require(removals == {11: 9, 6: 9} and len(directed) == 1908, "directions")
    print("Six intervals, 1908 directed side choices, 477 triples, 1431 trace entries.")


def prime(p):
    return p >= 2 and all(p % a for a in range(2, isqrt(p)+1))


def quartic(e, f):
    return 4*(f*f-e*e)**2 - 3*(e*f)**2 - f*(2*f*f-e*e)


def check_old_stage(e, f):
    b = f*f-e*e
    return (f >= 5 and f < 3*e < 2*f and 2*b >= f*(e+1) and
            2*b >= f*(f+1) and 2*e*e < f*(f-1) and
            50000*e+11250 < 33547*f and 5000*e+1219 < 3353*f and
            quartic(e, f) > 0)


def audit_counts(emit):
    index = read_csv(C / "numeros.csv")
    old = {int(r["N"]): r for r in index}
    require(len(old) == len(index) == 1109, "number table")
    # Direct check of just the corrected row. b >= 2f-1 and Q > f^2.
    limit = max(old)
    f = 2
    while (2*f-1)*f*f <= limit:
        for e in range(1,f):
            if gcd(e,f) != 1:
                continue
            product = (f*f-e*e)*(2*f*f-e*e)
            for t in range(1,isqrt(limit//product)+1):
                require(product*t*t not in old, ("alpha",e,f,t))
        f += 1
    require(Counter(r["veredicto"] for r in index) ==
            {"excluido": 678, "otra_opcion": 259, "clasico": 172}, "status totals")
    by_n = defaultdict(set)
    sources = {}
    records = read_csv(C / "representaciones.csv")
    for row in records:
        n, e, f, t = (int(row[k]) for k in ("N", "u", "v", "t"))
        name = row["fila"]
        require(t > 0 and n % (t*t) == 0 and gcd(e, f) == 1, row)
        key = (name, e, f, t)
        require(key not in by_n[n], ("duplicate", row))
        by_n[n].add(key)
        if row["motivo"] == "altura":
            require(n not in sources and 0 < e < f and name == "beta" and t == 2, row)
            require(n == 4*(3*f*f-e*e) <= 10**6 and e*(e+f) > f*f, row)
            require(check_old_stage(e, f), ("earlier beta rejection", n))
            sources[n] = (e, f)
    require(len(records) == 8893 and set(sources) == set(by_n) == set(old), "scope")
    targets = {n for n, r in old.items() if r["veredicto"] == "excluido"}
    # Reclassify the 678 using the new sign and external boundary tests alone.
    # Do not rely on the labels in representaciones.csv for this implication.
    hist = Counter()
    reasons = Counter()
    for n in targets:
        d = n//4
        require(n == 4*d and d > 6 and all(d % (a*a) for a in range(2, isqrt(d)+1)),
                ("squarefree kernel", n))
        require(not any(isqrt(n-a*a)**2 == n-a*a for a in range(isqrt(n)+1)),
                ("two squares", n))
        require(n % 16 in (8, 12) and not (n % 8 == 0 and prime(n//8)), n)
        require(old[n]["restantes_antes"] == "1" and old[n]["restantes_despues"] == "0", n)
        for name, e, f, t in by_n[n]:
            hist[name, t] += 1
            require(0 < e < f and t in (1, 2), (name, n))
            if name == "beta":
                require(t == 2 and d == 3*f*f-e*e, n)
                if 3*e < f:
                    reasons["band"] += 1
                else:
                    require(e*(e+f) > f*f, ("surviving beta", n, e, f))
                    reasons["height"] += 1
            elif name == "W":
                require(t == 2 and d == 2*f*f-e*e and 2*e != f, n)
                require(2*e < f or (e >= 2 and 2*(f-e) < f), n)
                reasons["W"] += 1
            elif name in ("theta", "doble"):
                require(n == (f*f-e*e)*t*t, n)
                if name == "theta":
                    require(t*e < 2*f, n)
                else:
                    require(f < 2*e and (t-1)*(f-e) < e, n)
                reasons["theta/double"] += 1
            else:
                raise ValueError(("other arithmetic row", n, name))
    require(hist == {("beta",2):1076, ("W",2):199, ("theta",1):672, ("theta",2):1054,
                     ("doble",1):631, ("doble",2):1009}, hist)
    require(reasons == {"band":189, "height":887, "W":199, "theta/double":3366}, reasons)
    known = read_csv(OUT / "known.csv")
    require(len(known) == 1 and known[0]["N"] == "668" and sources[668] == (5, 8), known)
    others = read_csv(OUT / "other_beta_pairs.csv")
    alternate = set()
    for row in others:
        n, e, f, u, v, t = (int(row[k]) for k in
            ("N","remaining_e","remaining_f","previous_e","previous_f","previous_scale"))
        require(n in targets and sources[n] == (e,f) and (e,f) != (u,v), n)
        require(("beta",u,v,t) in by_n[n] and t == 2 and 3*u < v, n)
        alternate.add(n)
    require(len(others) == len(alternate) == 28, "v4 cross-reference")
    new = sorted(targets-{668})
    table = []
    for n in new:
        e, f = sources[n]
        sector = "other"
        if prime(n//4):
            require(n//4 % 12 == 11, n)
            sector = "4p"
        if n % 12 == 0 and prime(n//12):
            require(n//12 % 12 == 1 and e % 3 == 0, n)
            sector = "12p"
        table.append([n, n//4, e, f, quartic(e,f), e*(e+f)-f*f, sector, len(by_n[n]),
                      "different_pair" if n in alternate else "none"])
    require(len(table) == 677 and Counter(r[6] for r in table) ==
            {"4p":211, "12p":71, "other":395}, "sectors")
    header = "N d e f quartic_margin height_margin sector all_rows Bonfioli_v4".split()
    path = OUT / "without_prior_verdict.csv"
    if emit:
        with path.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([header] + table)
    with path.open(encoding="utf-8", newline="") as f:
        require(list(csv.reader(f)) == [header]+[list(map(str,r)) for r in table], "scope CSV")
    print("678 numbers, 4641 representations, boundary and height alone suffice.")
    print("668 credited separately. 677 without a located verdict, including 28 other-pair hits.")
    return targets, sources


def catalog(root, targets, pairs):
    refs = json.loads((OUT / "catalog_sources.json").read_text())["records"]
    def lines(key):
        rec = refs[key]
        raw = (root / rec["path"]).read_bytes()
        oid = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        require(len(raw) == rec["bytes"] and oid == rec["blob"], ("source version", key))
        return [l for l in raw.decode("utf-8").splitlines() if l and not l.startswith("#")]
    def read(key):
        return list(csv.DictReader(lines(key), delimiter="\t"))
    undecided = set(map(int, lines("bcu")))
    require(len(undecided) == 52045 and targets <= undecided, "v6 unresolved")
    v8 = read("b8")
    require(len(v8) == 505 and {int(r["N"]) for r in v8} & targets == {668}, "v8.1")
    require(any(r["N"]=="668" and r["verdict"]=="NO" and
                r["theorem_or_witness"].endswith("no_dissection_668") for r in v8), "668")
    for key, size in (("b5",117), ("b6",132)):
        rows = read(key)
        require(len(rows)==size and not {int(r["N"]) for r in rows} & targets, key)
    rows = read("bR")
    require(len(rows)==3204, "v4 size")
    found = sorted((int(r["N"]),int(r["e"]),int(r["f"]),int(r["M"]),r["theorem"])
                   for r in rows if int(r["N"]) in targets)
    expected = sorted((int(r["N"]), int(r["previous_e"]), int(r["previous_f"]),
                       int(r["previous_scale"]), r["Bonfioli_theorem"])
                      for r in read_csv(OUT / "other_beta_pairs.csv"))
    require(found == expected and all((u,v) != pairs[n] for n,u,v,t,k in found), "v4")
    print("Bonfioli. Five exact source files agree.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="also recompute signs and censuses")
    parser.add_argument("--catalog", type=Path, help="root of the cited Bonfioli snapshot")
    parser.add_argument("--emit-scope", action="store_true", help="regenerate the 677-row CSV")
    args = parser.parse_args()
    if not args.emit_scope:
        manifest()
    coverage()
    targets, pairs = audit_counts(args.emit_scope)
    if args.catalog is not None:
        catalog(args.catalog, targets, pairs)
    if args.full:
        for script in ("signos.py","contraste.py","casos.py","directo.py","sectores.py"):
            subprocess.run([sys.executable, "-B", str(C/script)], check=True, cwd=C)
    print("Arithmetic audit passed. Geometric results are cited inputs.")


if __name__ == "__main__":
    main()
