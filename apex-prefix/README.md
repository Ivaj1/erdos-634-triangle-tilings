# Erdős 634 · From the apex to the height obstruction

**Ivaj · Separate note for review · 28 December 2026**

[Illustrated proof](Apex634.pdf) · [Geometric proof](PREFIX.md) · [All representations](COUNTS.md) · [Row ledger](scope.csv) · [Recorded checks](CHECKS.txt) · [Preceding review](../review-bwq59z/Review634.pdf)

## Statement

Take coprime integers $0<e<f$ and put $a=ef$, $b=f^2-e^2$, $c=f^2$, $P=3f^2-e^2$. Suppose the closed triangle of sides $(2fc,2fc,2eP)$ is a finite union of closed triangles of sides $(a,b,c)$, with disjoint interiors and exact coverage. Reflections and T-junctions are allowed.

The proposed proof of **Theorem A** shows that $e^2+ef<f^2$ is necessary. The area count of the prescribed pair is $N=4P$. The result gives no converse. This is a written proof for further checking. See the [audit and dependency map](AUDIT.md) for the transverse T-junction repair in Part I §§4 and 6, the scope of the external theorems and the tests performed.

The preceding [direction note](../review-bwq59z/README.md) left a first possible failure of the apex walk. Part I of the new PDF treats that failure. It reconstructs the relevant parts of Denis Paliy's method for the needed range and stops as soon as the **sum** of the two step counts reaches $f$. It does not use an external height, axis, corner-grid or direction lemma. The direction proof is reproduced in Part II. Part III uses the unchanged computer-assisted arithmetic certificate of the original submission [bwq59z](https://erdosproblemaday.com/submission/bwq59z). There is no claim of a new decidability result, external validation, priority, or a solution for arbitrary integers or for 6859.

## What to review

* Part I §§1–2 set up the two banks at a junction. Rule S follows the first opposing non-$a$ side on a diagonal. Rule D also rules out reflection for the stronger transverse hypothesis. Rule P turns a pair of matches into an actual forward sector. All prefix tests refer to chains that are actually supplied.
* §§3–4 test the first common endpoint of a turn and prove an earlier conflict by descent on the cost plus width of an earlier supporting row. The line can overrun the alignment horizontally. The reverse strip bounds how far.
* §5 treats the transposed row, especially a mirror immediately after a reflected last slant. Its induction decreases the preceding width and then the column length. §§6–7 handle the exchange $ec=fa$ without assuming that a long cover is pure. The total available before the last step is $F=f-1<2e$.
* §8 verifies the hypotheses at the actual apex and after every kind of turn or straight continuation. §9 uses the depth obstruction. If $2e^2>f^2$, even the endpoint of the forced prefix is too deep. If $2e^2<f^2$, the endpoint gives a forbidden positive sum. Equality cannot occur.
* Part II §§1–6 and 8 bound the directions using the central tile and the exterior coset. §7 gives the earlier grid subtraction **under its additional grid hypothesis**. That subtraction takes place on the disjoint populations before dividing by $2b$. No assertion that a grid is present is needed for Theorem A.
* Part III gives the whole-side descent, including horizontal steps and unequal contacts, and the separation argument. The six certificate sequences and the associated proof of the finite test are included. Part IV derives the small-scale tests and rechecks the entire list.

The figures in the PDF show local configurations in the proof. They do not claim a tiling of a forbidden pair. The incidence arguments in Part I §§3–8 are written. A first $C_1$ after a horizontal overrun can meet a through edge at its transverse start. The present revision treats this case separately and proves exactly the range needed for that first run.

## Scope of the 677

The list is [without_prior_verdict.csv](../data/without_prior_verdict.csv). Its name records the limited [historical comparison](../REFERENCES.md) made previously. In particular, Bonfioli's known exclusion of the single integer $N=668$ is separate. There are 211 counts of the form $4p$, 71 of the form $12p$ and 395 others for primes $p$. None of these labels is a general claim about all primes.

An exclusion of a pair alone gives no verdict on its count. **The global conclusion additionally uses** the general similar, right and commensurable cases, Laczkovich's angular classification and the side rationality result of Beeson and Zhang, identified with references in [COUNTS.md §1](COUNTS.md). This note does not reprove those general theorems. Part IV rederives the scales and the required theta, double-angle, W and lower-beta side tests. Their sources include the work of Paliy and Vico Bonfioli.

For the 677 integers the independent inversion gives the following exact totals.

| Family | Scale 1 | Scale 2 | Reason |
|---|---:|---:|---|
| theta | 672 | 1,053 | base |
| double angle | 631 | 1,008 | leg |
| W | 0 | 198 | 86 below half, 112 above |
| beta | 0 | 1,075 | 189 lower, 176 too deep, 710 height certificate |
| all other forms | 0 | 0 | exact inversion |
| total | 1,303 | 3,334 | 4,637 rows |

Each count has a main beta pair using the height certificate, 398 with $J=24$ and 279 with $J=27$. The 710 rows using it include 33 additional pairs with $J=27$. The 176 rows too deep for the target occur at 168 counts. The 189 lower cases split into 161 with $4e<f$ and 28 with $3e<f\le4e$. These 28 triples coincide here with the earlier different-pair catalog hits. The row ledger uses the historical label `doble` for double angle.

## Alpha inversion regression

For the alpha row $(x,y)=(b,Q)$ one has $e^2=y-2x$. The [public enumerator](../certificates/casos.py) already uses this sign at commit 7bfa1e1. The checker compares the historical and corrected signs on all 1,109 archived counts, verifies all 8,893 keys, performs a forward alpha scan and checks 8,129 primes in the auxiliary domain. The regression controls recover $(3,5)$ at coefficient 656 and reject $(1,2)$ at 45. There is no alpha representation on either tested domain.

## Reproduction

From this directory in a complete clone, use Python 3.10 or later with the standard library. The commands below read the archived trace. They do not rerun the two 477-triple sign computations.

```sh
sha256sum -c MANIFEST.sha256
python3 -B check.py
python3 -B check_alpha.py
python3 -B ../review-bwq59z/check.py
python3 -B ../review-bwq59z/recount.py
python3 -B ../audit.py
```

The first checker tests exact angle arithmetic, all thirteen squared-area identities with a proved interpolation bound, an example of each inverse map, six unsupported exclusions, every row and every count. The earlier commands retain their historical scope messages. To regenerate the polynomial results as well run `python3 -B ../audit.py --full`. For the methods see [the earlier instructions](../README.md). The earlier, conditional status statements describe that earlier version.

Use Lean 4.12.0 with its standard library. No external Lean project is needed.

```sh
lean -DwarningAsError=true Prefix634.lean
lean -DwarningAsError=true Boundary634.lean
lean -DwarningAsError=true ../review-bwq59z/Height634.lean
```

* [Prefix634.lean](Prefix634.lean) proves whole-cover counts for both length conventions from the length equation and a Bézout identity. It checks angular coefficients and the index, transfer, mirror and strip inequalities. Its `prefixInduction` states the geometric extension as a hypothesis. The justification of that hypothesis is Part I of the written proof. The two added lemmas check the inequalities used for the additional T-junction case.
* [Boundary634.lean](Boundary634.lean) proves the stopped-block lemma from the no-adjacent-gamma rule, the orientation dichotomy for any block length and the long-cover word implication from its local hypotheses. In the last application take the prefix through a hypothetical first gamma start. The predecessor and reverse conditions on that prefix follow from Part I §6.
* [Height634.lean](../review-bwq59z/Height634.lean) checks arithmetic implications for the populations, caps and height contradiction. None of the Lean files encodes the full Euclidean tiling model or all the polynomial signs.

For a PDF rebuild use Pandoc, pdfLaTeX with the standard LaTeX packages listed in [Apex634.tex](Apex634.tex), Latin Modern and TikZ. Run `python3 -B typeset.py`. The output is `typeset/Apex634.pdf`. Part II is drawn from [DIRECTIONS.md](../review-bwq59z/DIRECTIONS.md), Part III from [GEOMETRY.md §1](../review-bwq59z/GEOMETRY.md) and [PROOF.md §§5–7](../PROOF.md), with cross-references and notation adapted for the combined text.

## Attribution

Ivaj is the sole listed author. OpenAI Codex (GPT-6) assisted with research, reconstruction, writing, illustrations, code and checks under Ivaj's direction. The local proof is indebted to Denis Paliy's manuscripts at revision `d5f1ec7bed4e368297166d347e19590dc2bb9b24`. The source map at the end of [PREFIX.md](PREFIX.md) distinguishes the original hypotheses from the ones used here. Bonfioli's side arguments and prior counts, Tony Montero Canete's computational criterion and the other earlier contributions retain their original attribution. This package is prepared for review.
