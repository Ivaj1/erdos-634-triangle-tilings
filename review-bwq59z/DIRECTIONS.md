# The direction estimate for the beta triangle

**Ivaj · Revision for review · 28 December 2026**

This is a proof for the prescribed beta shape at scale two. Sections 1–6 prove the population bound and its conversion to an exponent estimate. Section 7 proves the specific grid subtraction. Section 8 gives a second proof of the same caps without a forced grid. No assumption on a long walk, a corner run or a direction bound occurs in Sections 1–6 or 8.

Much of the method is due to [Denis Paliy](#sources). In particular the incidence tree, the two moments, the cyclic current estimate and the interval induction are his. Here we specialize the argument, use only three cyclic factors, keep the tile sets in the induction and root at a **coset**. The last choice allows the central apex tile to protect the gap between the two exceptional indices.

## 1. Statement and coordinates

Let $0<e<f$ be coprime integers. Write

$$
a=ef,\quad b=f^2-e^2,\quad c=f^2,\quad P=3f^2-e^2,\quad r=e/f.
$$

Assume a finite tiling of the closed isosceles triangle of legs $2fc$ and base $2eP$ by closed triangles of sides $a,b,c$, with exact union and pairwise disjoint interiors. Reflections and contacts with unequal subdivisions are allowed. The model exists since $0<r<1$. Orient the base horizontally, apex above.

**Direction theorem.** Write $w=\exp(-i\delta)$ with $2\cos\delta=r$, $\pi/3<\delta<\pi/2$. Each side has a unique unoriented direction $\pm w^k$, $k\in\mathbb Z$. For every such $k$,

$$
 |k|\le 3\left\lfloor\frac{4P}{2b}\right\rfloor. \tag{A}
$$

If the tiling also contains the exterior grid specified in Section 7, the original estimate is

$$
 |k|\le 3\left(2+\left\lfloor\frac{4P-f^2}{2b}\right\rfloor\right)-3 . \tag{B}
$$

In particular, **either** route gives, under $2e^2<f^2$,

$$
 |k|\le J,\qquad J=\begin{cases}24&25e\le16f,\\27&25e>16f.\end{cases}
$$

For the normalization, the angles opposite $a,b,c$ are $\alpha=\pi-2\delta$, $\beta=3\delta-\pi$, $\gamma=\pi-\delta$. They are positive, sum to $\pi$, and their sines divided by $\sin\delta$ are $r,1-r^2,1$. The target base angles are $\beta$ since $\cos\beta=r(3-r^2)/2$. Its apex angle is $3\alpha$, its altitude $2fb\sin\delta$, and by area the number of tiles is

$$
 N=\frac{(2eP)(2fb\sin\delta)}{ab\sin\gamma}=4P .
$$

The exterior exponents are $-3,0,3$. The number $\delta/\pi$ is irrational. Indeed if $w^n=1$ for $n>0$, $r$ is a root of the monic integer polynomial $S_n(X)-2$, where $S_0=2,S_1=X,S_{j+1}=XS_j-S_{j-1}$, since $S_n(r)=w^n+w^{-n}$. A rational root of a monic integer polynomial is integral.

Up to cyclic order the two counterclockwise lists of directed edge vectors, with a common sign $\sigma=\pm1$, are

$$
 A:\ \sigma(bw^{j+2},cw^j,aw^{j+3}),\qquad
 B:\ \sigma(bw^{j+1},aw^j,cw^{j+3}).
$$

Both sums vanish by $w+w^{-1}=r$. The determinants of the first two vectors are positive and the length orders are opposite, so side-side-side gives both hands. Starting with a boundary side, this description propagates across any positive-length contact. The contact graph is connected by a generic polygonal path between interior points avoiding the finite vertex set and transversal to edges. Irrationality gives uniqueness. We call $j$ the **lower index** of the tile. Its class is $j\bmod3$. The two sides of lengths $a,c$ have exponents $j$ and $j+3$.

## 2. Labels for whole sides, including T-junctions

Use $C_b=\mathbb Z/b\mathbb Z$ and $u=-e/f$ in $C_b$. Both $e,f$ are units there and $u^2=1$. Take three copies $H_i$ of $C_b$, for $i=0,1,2$. Work with reduced words in their nonzero elements, successive letters from different copies. Right multiplication appends a letter, combining adjacent letters in the same copy and deleting a zero sum. The inverse reverses the word and negates each letter. This is the free product of the three copies. Equivalently the append operations and their inverses act on reduced words, and a reduced sequence starting at the empty word gives precisely that word.

For a whole side directed along $\sigma w^{i+3m}$ assign an increment in $H_i$ by

| length | $c$ | $a$ | $b$ |
|---|---:|---:|---:|
| increment | $\sigma f u^m$ | $\sigma e u^m$ | $0$ |

The zero increment is the identity in every copy. The lower and upper increments of each tile cancel since $f+eu=e+fu=0$ in $C_b$.

On a maximal interior straight interface the two banks partition it into whole sides. Indeed an interior end of a whole side cannot stop the interface while a side on the other bank continues straight through. Cut at **common** endpoints of the partitions to get blocks. On a block of fixed exponent, reading both banks in the same direction gives equal total increments. Multiply the equality of lengths by $\sigma u^m/f$ modulo $b$ to see this. At any intermediate subdivision point take the increment of the prefix on the bank ending there. If both end there they agree. There cannot be an additional corner in the interior of a side on each bank, since two straight sectors already fill a disk. Differences of successive prefix values assign increments to elementary subsegments, reversing on reversal. They telescope to the prescribed value on each whole side, including a whole $b$ side with subdivisions. Exterior sides need no subdivision, since at an interior point of such a side its inward half-disk is occupied.

Label the apex by the empty word and integrate these increments by right multiplication along the subdivided edges. This is path independent. Each tile face has product the identity by the whole-side rule. In a disk the boundary of any closed edge walk follows from these face relations and immediate reversals. For instance, split the walk at repeated vertices and fill each simple loop by its interior faces. One can triangulate every face from a new center with spoke increments chosen from the partial boundary products. The resulting triangular disk contracts each loop by triangle moves and backtracking. Thus the labels at all tile corners are defined.

A coset $F=gH_i$ is the set obtained by appending an arbitrary element of $H_i$ to $g$. The graph with word nodes and coset nodes, joined by membership, is a tree. It is connected by reading words. A simple cycle would give a nonempty sequence of nonzero letters, consecutive letters in distinct copies since each word belongs to just one coset per copy, returning to its start. Reduced words exclude this. We **root this tree at $F_0=H_0$**. Every corner on the exterior has label in $F_0$ because all exterior exponents are multiples of three.

Assign a tile to the unique coset of its class containing its three corner labels. Both ends of its $b$ side have the same label. On an interior block all endpoint labels belong to a single coset of the class of the block, by the prefix construction. All tiles using an $a$ or $c$ side there are assigned to that coset, called the owner. On a block with only $b$ sides all their endpoint labels agree. An exterior $a,c$ owner must be $F_0$. We need only the finite subtree spanned by the assigned cosets and $F_0$, keeping intermediate nodes if needed. For a nonroot coset its **attachment** is the adjacent word toward the root. At the root distinguish the empty word in its place.

## 3. Endpoint measures and the two exceptions

In a coset $F$ of class $i$, give the labels additive coordinates $y\in C_b$ by choosing the attachment as zero. A tile's directed lower side departs from the label of the $b$ side and its upper side returns to that label. Let $\mu_j$ be arrivals minus departures of the lower sides of tiles of $F$ at lower index $j$, as an integer measure on the labels. The total endpoint measure of its $a,c$ sides of physical exponent $j$ is $\mu_j-\mu_{j-3}$.

On every interior block the two banks telescope with opposite signs, and a $b$ side contributes zero. Ownership therefore gives $\mu_j-\mu_{j-3}=0$ except possibly at $F_0$ with $j=-3,0,3$. By finite support, $\mu_j=0$ everywhere except possibly for

$$
 (F,j)=(F_0,-3),\quad(F_0,0).
$$

In particular at any lower index $h$ in a nonroot coset the signed sums $A_h,B_h$ of the common tile signs of the two hands satisfy

$$
 fA_h+eB_h\equiv eA_h+fB_h\equiv0\pmod b . \tag{1}
$$

Indeed the first moment of $\mu_h$ gives the first congruence after cancelling the unit $u^m$. Multiply by $e/f$ for the second.

## 4. A local balance for a part

In $i+3\mathbb Z$ permit a cut between $j,j+3$ only when **no strict descendant coset** has a tile of lower index in $(j,j+3)$. A part $U$ is a consecutive piece of this entire progression between permitted cuts, possibly unbounded at either end. We establish the following cost from first principles.

> If $U$ contains neither exception of its own coset and contains at least one of its tiles, then at least $2b$ tiles assigned to that very coset have lower index in $U$.

Use only these tiles of $F$ for the counts below. Each lower increment $\sigma f u^m$ or $\sigma e u^m$, $j=i+3m$, is a signed copy of $f$ or $e$, interchanged with a sign reversal for odd $m$. The type and sign are taken from this rule even if residues coincide. Write $X_y,Y_y$ for signed counts of the two resulting types departing from label $y$. We need

$$
 fX_y+eY_y\equiv0\pmod b \quad\text{for every }y . \tag{2}
$$

For $y$ other than the distinguished label, take the union $\mathcal B$ of all cosets beyond $F$ through the word $y$. They are strict descendants. Let $Z_v$ be their signed sum of physical lengths at exponent $v$ divided by $b$, where $w^v$ determines the positive sign. A group of their tiles of lower index $h$ in one coset contributes at $h,h+1,h+2,h+3$ respectively

$$
 D=\frac{f(fA_h+eB_h)}{b},\quad B_h,\quad A_h,\quad
 G=\frac{f(eA_h+fB_h)}{b}.
$$

These numbers are integers by (1), and $fD-eG=fA_h$.

**Boundary check.** For $v\not\equiv i\bmod3$, $Z_v$ equals the negative of the signed number of $b$ sides of $F$ at $y$ with exponent $v$. To verify this, on each block owned in $\mathcal B$ replace all its $a,c$ sides by the negatives of all $b$ sides on both banks. Lengths at the same exponent are preserved. This cancels the original $b$ sides belonging to $\mathcal B$ on those blocks. A block of $b$ sides alone pairs equal whole sides, with a common label. A coset inside and one outside $\mathcal B$ can share a label only through $F$ at $y$, by the tree cut. Thus the remaining terms across this cut are negative $b$ sides of $F$ at $y$ and positive $b$ sides in $\mathcal B$ on blocks owned by $F$. The latter have class $i$. Conversely every $b$ side of $F$ at $y$ has class different from $i$, so its opposite owner or paired $b$ tile lies beyond $F$ at $y$.

For clarity about the exterior, a nonroot $F$ at such a $y$ cannot meet the exterior there, and no coset beyond $y$ can meet it either. The path to the root would then run through an exterior label, which is incident to the root. If $F=F_0$, any exterior $b$ side in the branch has class $0=i$, while a $b$ side of $F_0$ itself has a different class and cannot be exterior. There are no exterior $a,c$ owners in the branch. This proves the boundary check including empty branches.

The negative of the left side of (2) is therefore congruent to

$$
 \sum_{j=i+3m\in U}u^m(fZ_{j+2}+eZ_{j+1}). \tag{3}
$$

The sum is finite in support. For a descendant group write $h=j,j+1$ or $j+2$ with $j$ in the full class progression. For $h=j$, only $fA_h+eB_h$ occurs after factoring out $u^m$, if selected. For $h=j+1$ or $j+2$ the cut rule puts $j,j+3$ together inside or outside $U$. If inside, the respective expressions are

$$
 fB_h+e(D+uG),\qquad f(D+uG)+euA_h .
$$

Since $D+uG\equiv A_h$, the first vanishes by (1) and the second by $f+eu=0$. This proves (2) except at the distinguished label. The sum over all labels of its left side is zero modulo $b$ by the first moments of $\mu_j=0$ for $j\in U$. This gives (2) there as well.

## 5. Why the cost is twice b

Write $n>0$ for the population of this part alone. Test its zero endpoint measure against $y^2$ modulo $b$. Since every increment has square $f^2\bmod b$, (2) gives

$$
 0\equiv2\sum_y y(fX_y+eY_y)+f^2 n\equiv f^2n\pmod b .
$$

Thus $b\mid n$. Suppose $n=b$. Put $L_0=f+e$, $d=f-e$, so $b=dL_0<L_0^2$. Project $y$ to $t=f^{-1}y\bmod L_0$. The signed $f$ steps project to steps of the same sign and signed $e$ steps to the opposite sign, each of length one. Let $P_t,Q_t$ count positive and negative projected steps leaving $t$. By (2) and zero endpoint measure respectively,

$$
 P_t-Q_t\equiv0\pmod{L_0},\qquad P_t-Q_{t+1}=I
$$

with $I$ independent of $t$, since inflow equals outflow at each $t$. If $I\ne0$, put $g_0=\gcd(L_0,|I|)$. Then $Q_{t+1}\equiv Q_t-I\bmod L_0$. The numbers $\min(P_t,Q_{t+1})=Q_{t+1}+\min(I,0)$ traverse, modulo $L_0$, one residue class modulo $g_0$, each representative $g_0$ times. Their sum is at least $g_0(0+g_0+\cdots+(L_0-g_0))=L_0(L_0-g_0)/2$. Hence

$$
 n=\sum_t(P_t+Q_{t+1})\ge L_0(|I|+L_0-g_0)\ge L_0^2>b .
$$

So $I=0$. Now $X=\sum_y X_y=\sum_y Y_y=Y$ over the integers and $n=b$ is even. Coprimality makes $e,f$ both odd, hence $d$ even. Summing (2) gives $b\mid L_0 Y$, so $d\mid Y$. The unsigned number $n_e$ of type $e$ steps has the parity of $Y$, hence is even.

For even $b$, $y^2$ is well defined modulo $2b$ on $C_b$ because $(y+b)^2-y^2=2by+b^2$. The same moment test now yields

$$
 0\equiv2\sum_y y(fX_y+eY_y)+f^2 b-bn_e\equiv f^2 b\pmod{2b},
$$

contradicting odd $f$. This proves $n\ge2b$.

## 6. Cover and disjoint populations

Give a closed interval of integer endpoints weight $\nu(I)=1+\lceil\operatorname{length}(I)/3\rceil$. Proceed from the leaves up to $F_0$. At $F$ collect the interval covers from its child cosets, through all intervening word nodes. Use the finite progression from the smallest to largest lower index in $F$, inserting missing indices and also including $-3,0$ at the root, extending the progression if necessary. If nothing is present, pass up the child intervals unchanged. Cut between successive indices exactly when the open gap meets no inherited interval. These cuts are permitted since the inherited intervals cover every strict descendant lower index. View the two outside parts as continuing to infinity for the cost proof. **No cut is imposed at the two outer ends.**

Skip parts with neither actual indices nor exceptions. In each retained part with $s$ finite progression indices, select one inherited interval meeting each of its $s-1$ internal open gaps. Count any repeat only once. An interval cannot be selected in two parts because it would cross a cut. Replace those intervals and indices by their hull, leaving unused intervals unchanged.

Let $\ell,q$ be the left and right extensions of the hull beyond the extreme indices of the part. For $s=1$ both are zero. Otherwise the selected intervals jointly meet at least

$$
 s-1+\lceil\ell/3\rceil+\lceil q/3\rceil
$$

open gaps of the same class on the infinite progression. Each interval responsible for an extension also meets an internal gap, so it meets every intervening open gap. An interval of integer length $h$ meets at most $1+\lceil h/3\rceil$ gaps. Their left endpoints lie in an open interval of length $h+3$ and are spaced by three. Consequently the new weight is

$$
 s+\lceil(\ell+q)/3\rceil\le 1+\sum_{\text{selected }I}\nu(I).
$$

This proves by induction that the total weight $W$ is at most the number of retained parts. A part containing an exception costs one free unit. Every other retained part has a set of at least $2b$ tiles by Sections 4–5. **These sets are pairwise disjoint**, since a tile has exactly one coset and exactly one part there. Interval merging never transfers ownership of a tile. If $p_*$ is the number of paid parts and $q_*$ the number of parts containing exceptions, then

$$
 W\le p_*+q_*,\qquad 2b\,p_*\le\sum_{\text{paid }U} n_U\le N,\qquad q_*\le2 . \tag{4}
$$

Discard intervals without actual lower indices. If $m$ intervals remain, their total length is at most $3(W-m)$. Each uncovered gap between them has length at most three. Indeed any positive-length contact identifies one exponent, so adjacent lower indices differ by at most three. A larger gap would disconnect the contact graph. There are at most $m-1$ gaps. The lower span is at most $3W-3$ and the span of all side exponents is at most $3W$. Both $-3$ and $3$ occur, so

$$
 |k|\le3W-3 . \tag{5}
$$

## 7. The requested subtraction before division

**Additional hypothesis for this section only.** In the fan with apex $0$ write $L=w^{-3},R=-w^{-1},S=w,K=-w^3$ from left to right. Assume the tiling contains the following entire triangular grid, or its reflection in the vertical axis. Let

$$
 p=cL,\qquad q=bR,\qquad T=0\quad\text{or}\quad T=(fc-ja)L,\quad 0\le j\le e,\quad j\in\mathbb Z .
$$

The grid has vertices $T,T+fp,T+fq$ and all cells of the integer lines $s,t,s+t$ in coordinates $T+sp+tq$, $s,t\ge0$, $s+t\le f$. The hypothesis is actual occurrence of these cells. Containment alone would be insufficient.

Indeed $q-p=a$ by $w+w^{-1}=r$. Both $T$ and $T+fp$ lie on the exterior leg, since $ea<fc$. At $T+fp=xL$ with $fc\le x\le2fc$, the horizontal width $2x\cos\beta\ge eP>fa$ contains $T+fq$ at distance $fa$ to the right. Convexity gives containment. The integer lines partition the coordinate triangle into $f(f+1)/2$ up and $f(f-1)/2$ down cells with disjoint interiors and full coverage. All have side lengths $c,b,a$ and lower index $-3$, since the $c,a$ exponents are $-3,0$. Reflection negates the exponents, giving lower index $0$.

For fixed $s=0,\ldots,f-1$, start at the up cell based at $(s,0)$. It owns an exterior $c$ side. The down cell across its $a$ side, when present, shares a $c$ side with the up cell based at $(s,1)$. Repetition reaches all cells in that strip. Each whole $a,c$ contact preserves the coset by Section 2. Thus **all $f^2$ cells belong to the root and have the same exceptional index**. A cut separates different indices only. Even if other tiles share the part, none of the grid tiles is in a paid part. This holds also in the shifted case, with no assumption on the opposite banks of the seams.

Equation (4) can therefore be sharpened before division to

$$
 2b\,p_*\le\sum_{\text{paid }U}n_U\le4P-f^2,\qquad
 W\le2+\left\lfloor\frac{4P-f^2}{2b}\right\rfloor . \tag{6}
$$

This is a bound on a sum of disjoint populations. Subtracting a grid size from an already rounded direction estimate would have no such justification. By (5) this proves (B). The quotient is $(11-4r^2)/(2-2r^2)$. It is below $8$ if $12r^2<5$, true for $r\le16/25$, and below $9$ if $2r^2<1$. Thus $W\le9$ or $10$, giving $J=24$ or $27$.

## 8. Avoiding the grid hypothesis

At the target apex the corner counts $x,y,z$ of angles $\alpha,\beta,\gamma$ satisfy $x-y+z=3$ and $-2x+3y-z=-6$, by independence of $\pi,\delta$ in their sum $3\alpha$. Thus $y+z=0$ and $x=3$. No straight sector fits. The successive directions are precisely $L,R,S,K$ of Section 7, since the successive angles are $\alpha$.

The central tile uses $cR,bS$ or $cS,bR$. In the first case the $c$ exponent is $-1$ and the $b$ exponent $1$, so it is hand $A$ with lower index $-1$. In the second they are $1,-1$ and it is hand $B$ with lower index $-2$. In both cases its coset has nonzero class, hence is a **strict descendant of the root coset**. This is why we chose the exterior coset as root even if some exterior sides are entirely made of $b$ sides.

Its lower index lies in $(-3,0)$. An inherited interval must cover that index, so the root cannot cut between its two exceptional indices. They occur in the same part even if one or both were inserted. Thus $q_*=1$. With no grid assumption, (4)–(5) now give

$$
 W\le1+\left\lfloor\frac{4P}{2b}\right\rfloor,\qquad
 |k|\le3\left\lfloor\frac{4P}{2b}\right\rfloor ,
$$

which proves (A). Here $(12-4r^2)/(2-2r^2)<9$ if $14r^2<6$, true for $r\le16/25$, and it is below $10$ if $2r^2<1$. The caps are again $24,27$. If the grid is available as well one may combine the two savings, giving $21,24$. No later argument requires the smaller caps.

## Sources

Denis Paliy, [DIRECTIONS §§1–4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DIRECTIONS.md), [FIBERS §§1,4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/FIBERS.md), [ORIENTATION](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/ORIENTATION.md), [BRANCH §§1–2](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BRANCH.md), [AXIS_CLUSTERS §§1–4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/AXIS_CLUSTERS.md) and [CORNER_BLOCK](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/CORNER_BLOCK.md), pinned to revision d5f1ec7. The general direction theorem there uses separate factors per owner component and roots at the identity label. Here merging by class is licensed by the direct block and tree argument, missing progression indices are allowed, and $y\mapsto f^{-1}y\bmod(f+e)$ supplies the projected cyclic coordinate. The grid membership in Section 7 already appears in Paliy's analysis. The purpose of this revision is to make the modified counting inference checkable and reduce its geometric dependencies. No priority claim is intended.
