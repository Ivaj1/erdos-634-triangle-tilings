# What geometry is still needed?

**Ivaj · 28 December 2026**

Use the notation and tiling hypotheses of [the direction theorem, §1](DIRECTIONS.md#1-statement-and-coordinates). Let $g=(\sqrt5-1)/2$. All angles, signs, counts, and the exterior root are established there. Throughout suppose $r>g$. Equality is impossible for rational $r$. We give an independent reduction to one specific possible failure of an apex walk. The last section separates this reduction from the continuing reliance on manuscript results.

## 1. An obstruction at any sufficiently deep integral level

Measure depth down from the apex in units of $c\sin\delta$. Thus the base has depth $H=2b/f$. We have $f>2$, and $\gcd(b,f)=1$ shows $H\notin\mathbb Z$.

**Depth lemma.** In the stated tiling no tile vertex has **integer depth at least $f$**.

If $2e^2>f^2$, then $H<f$ by geometry alone. In the other case $2e^2<f^2$ because $e/f$ is rational. Suppose a tile vertex has depth $f+t$, $t\ge0$ integral. It has strictly positive height above the base,

$$
 H-f-t=f(1-2r^2)-t.
$$

There is a path to the base along whole tile sides with nonincreasing height. At an interior corner take a small disk omitting nonincident tiles. The incident sectors cover it with disjoint interiors. No incident tile can contain the point in its interior. If all sectors are corners, the consecutive angular gaps are less than $\pi$, so there is a strictly descending ray beginning a whole side. If a side passes straight through, it is the only straight sector. On its opposite bank both rays along its line begin whole sides, since there is a corner there. Choose the descending one or, on a horizontal line, the rightward one. These rules strictly decrease the lexicographic pair (height, negative horizontal coordinate). Endpoints form a finite set. On reaching a leg, follow whole boundary edges down to its foot. A boundary side is covered by whole edges by containment and finiteness, and no other tile corner can lie inside one of these edges since its inward half-disk is occupied. This also handles a starting vertex on a leg. A step can pass over corners on the opposite bank.

Define $U_0=0$, $U_1=1$, $U_{j+1}=XU_j-U_{j-1}$, so $U_j(r)=\sin(j\delta)/\sin\delta$. Each positive drop has the form $|F(r)|$ for

$$
 F\in\{U_j,XU_j,(1-X^2)U_j:1\le j\le J\}.
$$

Indeed the side length divided by $c$ is $1,r,1-r^2$ respectively and $j$ is the absolute exponent. Horizontal steps contribute zero. The grid-free bound [§8](DIRECTIONS.md#8-avoiding-the-grid-hypothesis) gives $J=24$ for $25e\le16f$ and $27$ otherwise. Add $t$ formal copies of $U_1=1$. This yields a nonempty list with sum $f(1-2r^2)$, ruled out by [Lemma B and its six certificates](../PROOF.md#5-the-arithmetic-height-lemma). This proves the depth lemma. It uses neither a corner grid nor an apex-walk assumption.

## 2. A shorter geometric target

Put $R=-w^{-1}$, $S=w$. Both rays are strictly inside the fan and both have vertical component $-\sin\delta$. Each whole step $cR$ or $cS$ increases depth by exactly one. The following single statement would suffice for Theorem A.

> **Prefix condition.** If $r>g$ and the tiling exists, there is a walk from the apex of $f$ whole tile edges, each vector $cR$ or $cS$.

Indeed its endpoint has depth $f$, impossible by §1. A tiling cannot carry even a single tile vertex at that level. We need no separate counter to reach $f$ along one axis. For a conditional proof via the original inputs, [HEIGHT_BOUND](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/HEIGHT_BOUND.md) at scale two excludes $H<f$. In the remaining strict range [AXIS](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/AXIS.md) gives the vertex $fcA+tcB$, $\{A,B\}=\{R,S\}$, integer $0\le t\le\lfloor H\rfloor-f$. Its depth is $f+t$, so §1 applies directly. The argument does not transfer the contradictory hypothesis of HEIGHT_BOUND to AXIS. These are two distinct manuscript implications.

## 3. The local geometry of one more step

Here is a way to isolate a smaller point to check in the walk proofs. It also gives an unconditional necessary configuration for any hypothetical counterexample. The bank and slant ideas follow [BAND §4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BAND.md). We prove the elementary continuation below with all angular cases stated.

An **up tile** at $P$ in ordered unit directions $A,B$ at angle $\alpha$ has vertices $P,X=P+cA,Y=P+bB$. Its angles at those vertices are $\alpha,\beta,\gamma$ in order. Its **slant** is the side $XY$ of length $a$. A slant is **clamped at $X$** if no edge on its opposite bank passes straight through $X$ along that line. It is **matched** if the opposite bank starts at $X$ with a whole $a$ reaching $Y$. At an interior $X$ a clamped slant always has an opposite side beginning there. This follows by inspecting a small disk at $X$.

Begin at the central apex tile, reflecting so it uses $cR,bS$. Follow its $c$ side in direction $A=R$, with $B=S$. Maintain one of the following descriptions on the other bank of the current $c$ side.

* **Paired.** It is the reflected up tile, with the same $c$ segment, angle $\alpha$ at $P$, and its other incident direction at $P$ the reflection of $B$ in the $A$ line.
* **Opposed by a bank beginning with $b$.** Since a point $D$ at the start of this part of the line, the followed bank has consecutive whole $c$ sides, and the opposite bank started there with a whole $b$.

These are the two initial possibilities by the three apex angles. We test a step only when the number of steps so far, including this step, is less than $f$. Every such actual endpoint $X$ is interior. Its vector from the apex is a nonzero nonnegative combination of $R,S$ and its depth is integral while $H$ is not.

**Slant test.** At $X$ require a match for each clamped slant of the followed up tile and, in the paired case, of its reflected mate. No match is assumed for an unclamped slant. This is a test whose failure will be described in §4.

If the test succeeds, a next step exists with the same descriptions. To see this, observe that $\gamma=2\alpha+\beta$, $\pi=3\alpha+2\beta$ and $\alpha/\beta$ is irrational, by the formula for $\delta$. Consequently any sector of angle $k\alpha$ filled by tile corners consists entirely of $k$ angles $\alpha$.

* In the bank beginning with $b$ case the endpoint $X$ lies strictly inside one opposite side along the line. Otherwise, with $1\le k<f$ successive $c$ sides from $D$, the length $kc$ would have a whole cover containing a $b$. Reduction modulo $f$ forces at least $f$ copies of $b$. Indeed, if $kc=xa+yb+zc$ with $y=hf>0$, then $(k-z-hf)f=(x-he)e$, so $x=he+tf$ and $k=z+hf+te$ for an integer $t$. Since $x\ge0$ implies $-t\le he/f<h$, we have $h+t\ge1$ and $k=z+(h+t)e+h(f-e)\ge f$, a contradiction. Thus the line supplies a straight sector at $X$. The slant is clamped, so its opposite tile contributes $\beta$ or $\gamma$. On the followed half-plane the angle left after the original $\beta$ and that match is $3\alpha$ or $\alpha$.
* In the paired case the two angles $\beta$ at $X$ are adjacent along the incoming segment. A straight sector elsewhere would leave $2\pi-2\beta-\pi=3\alpha$ for corners. At least one slant is clamped since the two slant lines are distinct. A match there contributes $\beta$ or $\gamma$, impossible in $3\alpha$. Thus there is no straight sector. Both matches occur, each contributing $\beta$ or $\gamma$. They are different tiles, since the sector between the two slants away from the incoming segment has angle $2\pi-2\beta>\pi$. The rest is $6\alpha,4\alpha$ or $2\alpha$. The forward continuation ray splits this fan exactly after three or one angles on each bank, since $\pi-\beta-\beta=3\alpha$ and $\pi-\beta-\gamma=\alpha$.

In either case the last $\alpha$ next to the forward ray on the followed side has edges along $+A$ and $+B$. If its $c$ edge follows $A$, continue straight. On the paired bank the next $\alpha$ either pairs with it or starts a $b$ bank. A through side on the opposite bank retains its original start $D$. If instead the $c$ edge follows $B$, turn and interchange $A,B$. Across that new $c$ lies either the matching tile with angle $\gamma$ and adjacent edge $b$ (one-angle gap), or the next $\alpha$ of the three-angle gap. That next $\alpha$ starts a $b$ or gives a reflected mate. The description is preserved at the turn as well.

## 4. What failure must look like

If all the tests succeeded through depth $f-1$, §3 would force the step to depth $f$. The depth lemma therefore implies that **a test must fail** in any such tiling. A failure requires a clamped terminal slant with a non-$a$ start opposite at $X$. In that event the opposite bank must straddle $Y$ on the slant. Otherwise the whole length $a$ would have an exact cover starting with a non-$a$. This is impossible since $c>a$, and the number of $b$ sides must be a multiple of $f$ whereas $fb>a$. Thus a specific straight sector at the far end is necessary.

Three elementary configurations at $P$ already rule out this failure for the tested tile.

1. The $b$ side $PY$ lies on an exterior leg. No through side on the different slant line fits at $Y$.
2. Across $PY$ a non-$b$ side starts at $P$. A whole opposite cover of $b$ would require a $b$ since $b$ is not divisible by $f$. Thus $Y$ is straddled in the $B$ direction and cannot have a second straight sector.
3. A reflected mate shares $PY$ with $\alpha$ at $P$. The two angles $\gamma>\pi/2$ at $Y$ exclude a straight sector.

In particular the initial test succeeds, for both tiles if paired. At the apex each other bank through an inner ray begins with $\alpha$ and a $b$ or $c$ side, or there is an exterior leg. This proves the first extension independently. At later stages the other bank may pass through $P$, or its $b$ may start with $\gamma$. Those possibilities cannot be eliminated simply by a drawing of a matching grid.

**Remaining proof obligation.** Rule out that first failure for the described walk up to total depth $f-1$, or otherwise supply a vertex forbidden by §1. Sections 3–4 leave open whether the tests always succeed. In Paliy's approach, [BAND §§1–3](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BAND.md), [LONG_RUN](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/LONG_RUN.md), [LONG_TURN](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/LONG_TURN.md) and [HEIGHT_BOUND §§1–7](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/HEIGHT_BOUND.md) develop matching across successive strips, reflected matches and alignments after turns. The numerical budget for testing only up to total $f-1$ has $2e>f$, $\beta<\alpha$ and at most one run of width $\ge e$, since $r>g$ implies $b<a$ and $2e>f$. This observation does not by itself prove the strip assertions. Their full verification, or a replacement proof, is outstanding here.

For the global counts one also needs the separate shape, scale and family reductions in [the input ledger](../REFERENCES.md#count-reduction). The standard grid of [CORNER_BLOCK](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/CORNER_BLOCK.md) is optional throughout this file.
