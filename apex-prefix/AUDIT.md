# Audit of the apex prefix

**Ivaj · Revision for BWQ59Z · 28 December 2026**

[Proof in four parts](Apex634.pdf) · [Local geometry](PREFIX.md) · [Counting argument](COUNTS.md) · [Checks](CHECKS.txt)

This note concerns a necessary condition at beta scale two and an application to a fixed finite list. It does not settle the general problem. The [first submission](https://erdosproblemaday.com/submission/bwq59z) and the [direction note](../review-bwq59z/README.md) remain available in their original forms. The dependencies described there refer to those versions.

## A contact that needs a separate argument

In Part I §6, after extending left to $L$, an initial $C_1$ has a transverse $b$ starting there. Excluding a corner neighbor of angle $\gamma$ is insufficient. A tile on the far bank can have an edge through $L$. In fact, in coordinates $A=0$, $B=\alpha$, consider the consecutive sectors
$$
[0,\alpha],\quad [\alpha,\pi+\alpha],\quad
[\pi+\alpha,\pi+\alpha+\beta],\quad
[\pi+\alpha+\beta,2\pi].
$$
They have angles $\alpha,\pi,\beta,\gamma$. The second is a straight sector. The $\alpha$ tile may start with $c$ along $+A$ and $b$ along $+B$. A lower $\gamma$ tile may use $b$ along $+A$, with its $a$ slant against the $\beta$ tile. A side through $L$ on the $B$ line can meet both the $b$ and the adjoining edge along $-B$. These sectors are consistent in a small disk. There is no assertion that this patch extends to a tiling. The final page of the PDF depicts the local test.

The revision makes two changes to the earlier argument.

1. In §4 the third conflict allows a run of width $d$ with the Rule S allowances $(e-t,t)$ and charge $t+d$. Only the original supporting run needs the recorded history. The induction parameter is its cost plus width. At an overrun the opposing run can only enter as a support for a bridge of width $w$. The turn then needs depth $e-t-d-w$ and extension $t+w$. The first is positive and the second can be relaxed to $t+d+w$. In the subsequent transfer the **original** supporting history strictly decreases, even when the opposing charge increases. Consequently an alignment of total $T$ ending in $C_2$ excludes a reversed terminal run with allowances $(e-q,q)$ whenever $T+q\le e$.
2. In §6 the first $C_1$ after an overrun only needs tests up to $w-e$. The exchange leaves exactly that many $c$ edges. In an unexchanged cover with a long internal suffix, its preceding prefix has at most that many. If a transverse chain from $L$ reaches a clamp after $q\le w-e$ sides, it gives the horizontal extension for the reversed vertical run in coordinates $(-B,-A)$. The through side prevents a further shift there. Before $L$ the chain on the earlier line has only straddles. This gives the forbidden allowances since $T+q\le h+1+w-e\le f-1-e<e$. If no such supplied chain reaches a clamp, Rule D applies through the required range. There is no assumption that a hypothetical chain continues after its last actual side.

The exterior straight sector in the tilted test is included explicitly. A tested up cell at a target corner would itself contribute a forbidden $\gamma$. These changes avoid inferring a whole neighbor from partial contact.

## Checks on the other geometric steps

| Part I | Issue | Reason the argument continues |
|---|---|---|
| §§1–2 | A wall can end, or an opposite edge can overrun a vertex. | Whole-cover arithmetic is used between clamps. The diagonal prescription is conditional on actual supplied sides. Each shift adjoins the previously supplied slant before applying purity. With a paired bank, a straight sector and two $\beta$ angles leave only $3\alpha$, inconsistent with the other clamped match. |
| §3 | The reversed strip can encounter a mixed cover or lose a predecessor. | Choose the earliest offending reversed run. A standard match forces the end of the initial $B_2$ block. The horizontal strip starts with a non-$b$ and has at most $n$ copies of $b$. Each forced terminal $b$ therefore has a predecessor. At iteration $i$ the transverse tests use $i+d\le n+k$. The parallel cover may contain $a$, but neither orientation ends in $\alpha$. |
| §4 | A chain can stop before its proposed length. | Failure of the universal straddle assertion supplies an existing clamped prefix. An earlier bridge has strictly smaller supporting cost plus width. The allowance argument above covers the asymmetric third case. |
| §5 | A reflected final slant can produce a new mirror. | The opposed column is pure $b$ between the two clamps, with word $B_2^qB_1^{i-q}$. Shorter internal tests reduce $i$. For $m\ge2$ the preceding row forces $q=0$ and a shorter reflected row. For $m=1$ the first alignment rules out terminal $C_2$. With terminal $C_1$, $q=i$ cannot fit the match and $q<i$ gives the elementary transposed test on the tail. The horizon decreases from $m+i$ by one on a parallel shift. |
| §§6–7 | An exchange $ec=fa$ or a turn after a long run can invalidate short covers. | Only one relevant width can reach $e$ since $F<2e$. The left-end tests above handle the mixed horizontal cover. The mixed bridge separately excludes $A_2$ after an initial $B_2$ block using the short supporting strip. In the unmixed bridge the exceptional reflected support uses $u'+m'+i\le F-e$. |
| §8 | The next step could reach a boundary or change bank. | An actual positive endpoint has integral depth, lies strictly between the legs and cannot be on the nonintegral base. At divergence a $b$ prevents a common endpoint on the remaining consecutive $c$ steps by the inventory. A turn is either paired or uses the bridge from the first opposing $b$. At depth $f-1$ only the actual next side is needed. |

## Dependency ledger

* For the prescribed pair, Part I proves the prefix under $r>g$. It counts both directions together. For $2e^2>f^2$ the endpoint is outside the target. For $2e^2<f^2$ the remaining height is $f(1-2r^2)$. Parts II and III apply the grid-free bound and Lemma B. Thus HEIGHT_BOUND and AXIS are no longer premises. Neither a forced corner grid nor an imported direction theorem is needed. Paliy's arguments are a substantial source throughout, as detailed in the source map in Part I. The proof does not establish his stronger separate-axis conclusion.
* The global application uses the external results listed in [Part IV §1](COUNTS.md). Laczkovich's published angular classification is used via the stated tables and the isosceles specialization. The classical count restrictions and the side rationality theorem are also external. The versions cited include preprints. Beeson–Zhang Theorem 1.2 requires a nonsimilar, nonright tile with angles not all commensurable with $\pi$. The three excluded branches are checked separately before invoking it. No assumption of equal edge contacts is imposed. The rationality of the sides permits rescaling to a primitive integral tile. It does not by itself give the scale factors. Part IV derives them by the signed boundary sums, then proves the small-scale exclusions needed here. No global exclusion is taken from Paliy's enumeration.
* The audit checked these statements and their applicability. It does not reprove the general classification and rationality literature or claim journal publication for every source. In particular the $120^\circ$ case uses the explicit theorem of Beeson and Zhang, independent of the older proof discussed in their appendix.

## Reproduction and limits

The incoming proof and the illustration set were checked before revision. The two source PDFs agreed page by page in text and rendering. The earlier bundled baseline used the historical alpha sign. This directory reads the [corrected public baseline](https://github.com/Ivaj1/erdos-634-triangle-tilings/commit/7bfa1e196f8328c2d6eee2dc8f3e90be3a79fcfc) and [direction note](https://github.com/Ivaj1/erdos-634-triangle-tilings/commit/df5a0bd862b86d8e8efc72739400ed4c9fb21dce) directly. The representation ledger agrees byte for byte with the supplied ledger. The two parent manifests cover 40 files.

* Lean 4.12.0 with warnings as errors reproduced the three source modules and 21 original axiom reports. The revision adds numerical lemmas `opposedTurn` and `transverseClamp`, bringing the total to 23. The reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The geometric extension is an explicit hypothesis of `prefixInduction`. The word lemmas have local hypotheses. The tiling argument and the incidence claims above remain written mathematics.
* The full arithmetic replay agrees with the [existing record](../review-bwq59z/full-audit.txt), including 477 triples, 1,431 polynomial records and 18 rejected perturbations. The alpha regression agrees on 8,893 keys for 1,109 archived numbers. Starting from the selected 677 integers, the 13 inversions produce 4,637 representations. The 1,075 beta rows split into 189 lower cases, 176 too deep and 710 using Lemma B. The [prior forward recount](../review-bwq59z/recount.py) gives the same 1,075 beta keys. The integer 668 was previously excluded by Vico Bonfioli and is outside this list.

Ivaj is the sole listed author. OpenAI Codex (GPT-6) assisted with the arguments, audit, revision, typesetting and computations. No human referee assessment is claimed.
