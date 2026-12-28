# Erdős 634 · Direction bounds at beta scale two

**Ivaj · 28 December 2026 · Revision for review of [bwq59z](https://erdosproblemaday.com/submission/bwq59z)**

[Read the note](Review634.pdf) · [Audit and limits](AUDIT.md) · [Full direction proof](DIRECTIONS.md) · [Geometry and outstanding step](GEOMETRY.md) · [Exact scope](SCOPE.md) · [Lean source](Height634.lean) · [Case ledger](beta_scope.csv)

## Short answer

Take coprime $0<e<f$, $a=ef$, $b=f^2-e^2$, $c=f^2$, $P=3f^2-e^2$, $r=e/f$, and $2e^2<f^2$. Assume a tiling of the triangle of sides $2fc,2fc,2eP$ by congruent triangles of sides $a,b,c$. Require a finite collection of closed triangles with exact union and disjoint interiors. Reflections and T-junctions are allowed.

The direction proof assigns tiles to disjoint sets by coset and part of a progression of lower indices. For $p$ nonexceptional occupied parts and $q$ exceptional parts, the interval cover has weight $W$ with

$$
 W\le p+q,\qquad 2bp\le\sum_{\mathrm{nonexceptional}\ U} n_U,\qquad q\le2 .
$$

Each population $n_U$ counts tiles of its own coset and indices. The two possible exceptions are the root indices $-3,0$. If the grid in [§7](DIRECTIONS.md#7-the-requested-subtraction-before-division) occurs, every strip starts on an exterior $c$ side and propagates through whole $a,c$ contacts, so all $f^2$ cells belong to the exterior coset. They have one exceptional index, even when shifted or reflected. A cut cannot split a single index of a coset. Hence

$$
 2bp\le4P-f^2,\qquad W\le2+\left\lfloor\frac{4P-f^2}{2b}\right\rfloor .
$$

The fraction is less than eight if $r\le16/25$, and less than nine throughout the stated range. Contact connectivity gives $|k|\le3W-3$ for every exponent. Thus $J=24$ or $27$. The bound on the **unrounded sum** is proved in §§2–7. It does not follow from a rounded direction bound alone.

There is a second argument. Root the incidence tree at the exterior coset. The central apex tile belongs to a strict descendant and has lower index $-1$ or $-2$. Its inherited interval meets the open gap $(-3,0)$. The root cannot cut there. Thus $q=1$, giving $W\le1+\lfloor4P/(2b)\rfloor$ with the same caps **without the grid hypothesis**. See [§8](DIRECTIONS.md#8-avoiding-the-grid-hypothesis). Paliy's method underlies both proofs.

## What this establishes

* The direction bound is proved here in the specified beta setting. The grid subtraction requires actual occurrence of the grid. The alternative proof removes that requirement.
* The arithmetic height lemma and the grid-free direction bound forbid every tile vertex of integral depth at least $f$ when $r>(\sqrt5-1)/2$. Depth is in units of $c\sin\delta$, with $2\cos\delta=r$.
* A prefix of $f$ whole $c$ steps along the two inner directions, in any order, would suffice for the contradiction. The local argument proves extension when the slant tests succeed and forces a particular first failure in any hypothetical counterexample. It leaves the general exclusion of that failure open.
* Theorem A remains conditional on Paliy's height and axis arguments or a replacement for that remaining step. The global count claims also use the independent reductions listed in [the input ledger](../REFERENCES.md). The proof does not decide Erdős 634 in general, does not claim 6859, and makes no claim of priority.
* The archived 677 integers have 1,075 beta representations. Of these, 189 fail the lower band, 176 use G1 and 710 use G2 plus the arithmetic obstruction. The 176 occur at 168 integers. All 677 require the middle-range geometric input on their main pair. Bonfioli's 668 is separate. The historical comparison is unchanged.

## File guide

The PDF starts with the requested reply on page 1 and diagrams on page 2. Pages 3–9 contain the full direction proof, pages 10–12 isolate the remaining geometry, pages 13–14 reproduce the arithmetic lemma, and page 15 details the count dependencies and Lean scope. The drawings use geometry from the illustrative ratio $5/8$ and do not purport to tile the target.

- The [repository root](../) retains the corrected earlier sources at [7bfa1e1](https://github.com/Ivaj1/erdos-634-triangle-tilings/commit/7bfa1e196f8328c2d6eee2dc8f3e90be3a79fcfc). Its formalization statements concern that earlier version. The 477 certificate triples and original case tables are unchanged. Keep this directory inside the checkout when running the scripts.
- [beta_scope.csv](beta_scope.csv) gives all 1,075 beta rows for the [677 counts](../data/without_prior_verdict.csv). Every scale is two. The pair column identifies the earlier comparison pair versus an alternative. The route column names the test. The two bound columns give the separate integer estimates for $|k|$. The certificate column selects a sufficient interval in [the archived table](../PROOF.md#6-the-full-certificate-for-3). The final column flags exactly the 28 earlier records on a different pair, all below the band. Empty fields mean that the height certificate is unused on that row.
- [Height634.lean](Height634.lean) uses only Lean 4.12.0 and Std. The statements expose their inputs. See [SCOPE.md](SCOPE.md) for the bridge to the arithmetic manuscript. The Lean checks include the three descendant congruences, short-cover arithmetic, nonintegrality of base depth, budget arithmetic, integer polynomial divisibility and the final strict-average contradiction. Neither the tiling geometry nor the 477 sign triples are formalized here.
- [check.py](check.py) verifies the archived manifest, directly enumerates the beta alternatives and compares the new ledger. The small regression tests use integer arithmetic. They check local identities and counters and cannot certify geometric existence or the full proofs. [CHECKS.txt](CHECKS.txt) records the actual verification output.

## Reproduction

Run from this folder with Python 3.10+ and, for the Lean step, the indicated official Lean toolchain. The arithmetic audit uses only the Python standard library.

```sh
sha256sum -c MANIFEST.sha256
python3 -B check.py
python3 -B ../audit.py
python3 -B recount.py
lean -DwarningAsError=true Height634.lean
```

The Lean file prints the axiom dependencies of selected results. Its checks use only standard kernel principles. The baseline audit reads the saved sign traces and checks coverage. Run `python3 -B ../audit.py --full` to repeat the coefficient checks and both enumerations. See the [earlier instructions](../README.md#reproduction) for the optional catalog comparison. This revision leaves those previously checked certificates unchanged. To regenerate the new ledger explicitly, run `python3 -B check.py --emit`.

To typeset the PDF from the Markdown sources run `python3 -B typeset.py`. The optional build uses Pandoc 3 and pdfLaTeX with Latin Modern, AMS, TikZ, titlesec, fancyhdr, booktabs, longtable, geometry and hyperref. It writes in `typeset/`. A normal TeX Live installation with those packages suffices. PDF metadata and pagination may vary by toolchain. No web access is used by the build.

## Attribution and review status

Ivaj is the sole listed author. OpenAI Codex (GPT-6) developed the proposed revision, wrote the text and programs, and performed the checks under Ivaj's direction. The geometric methods and existing conclusions of Denis Paliy and Vico Bonfioli remain theirs. Paliy's sources are pinned in [the direction proof](DIRECTIONS.md#sources) and [the archived references](../REFERENCES.md). This package is a review draft. The question addressed is the supplied review request about the modified direction estimate. It makes no assertion that this revision has received independent human or external certification.
