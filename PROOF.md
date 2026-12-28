# A height obstruction at beta scale two

**Ivaj** · Research manuscript · 28 December 2026

[Scope and reproducibility](README.md) · [Arithmetic consequences](COUNTS.md) · [Sources and input ledger](REFERENCES.md)

## 1. Statement and proof boundary

Take coprime integers $0<e<f$. Set

$$
a=ef,\quad b=f^2-e^2,\quad c=f^2,\quad P=3f^2-e^2,\quad
r=e/f,\quad g=(\sqrt5-1)/2 .
$$

The model tile has sides $(a,b,c)$. Write $T_2(e,f)$ for the isosceles triangle with sides $(2f^3,2f^3,2eP)$. A tiling consists of a finite collection of congruent closed nondegenerate triangles with pairwise disjoint interiors and union exactly the target. Thus every tile lies in the target. Both reflected copies and T-junctions are allowed. No matching of vertices across an interface is assumed.

**Theorem A (geometric consequence of the stated manuscript inputs).** If the specified tile tiles $T_2(e,f)$, then

$$
\boxed{e^2+ef<f^2},\qquad\text{equivalently}\qquad r<g .
$$

The exterior triangle and the tile are both prescribed in this statement. Passing to all triangles for a fixed count is a separate step in [COUNTS.md](COUNTS.md).

The algebraic obstruction in Sections 5–7 needs only a representation of a positive height by a list of possible drops. Its proof uses integer polynomial certificates over six entire intervals. The geometric passage to this representation uses the following results of Denis Paliy, with their dependencies, at revision [d5f1ec7](https://github.com/DenisUkranian/erdos-634-tilings/tree/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13). They are manuscript inputs, with the exact scope given below. The present note does not certify their proofs.

* [G1](REFERENCES.md#geometry) bounds the height at any integer scale at least two.
* [G2](REFERENCES.md#geometry) provides a vertex reached by the apex walk in a strict subinterval of ratios at scale two.
* [G3](REFERENCES.md#geometry) forces a triangular grid on an exterior leg. Both locations of the grid are allowed.
* [G4](REFERENCES.md#geometry) gives the component cost and the interval induction in the proof of the direction bound. We use the disjoint counting argument in that proof. Its numerical conclusion alone would not license the subtraction in Section 3.

These implications suffice without invoking a quartic necessary condition, a prime exclusion, or a former packing lemma of Beeson.

## 2. Coordinate normalization and both hands

Define $2\cos\delta=r$ with $\pi/3<\delta<\pi/2$ and $w=\exp(-i\delta)$. The angles opposite $a,b,c$ are

$$
\alpha=\pi-2\delta,\qquad\beta=3\delta-\pi,\qquad\gamma=\pi-\delta .
$$

Indeed they are positive, sum to $\pi$, and their sines divided by $\sin\delta$ are $r,1-r^2,1$. In particular $3\alpha+2\beta=\pi$. Since $\cos\beta=r(3-r^2)/2$, the base angles of the target are both $\beta$ and its apex angle is $3\alpha$. Its altitude above the horizontal base is $2fc\sin\beta=2fb\sin\delta$. The ratio of target area to tile area is

$$
\frac{(2eP)(2fb\sin\delta)}{ab\sin\gamma}=4P.
$$

Put the apex at $0$ and the base below it. In order from left to right, the two outer and two inner rays of the apex fan have unit vectors

$$
L=w^{-3},\quad R=-w^{-1},\quad S=w,\quad K=-w^3.
$$

The two outer vectors have negative vertical component $-\sin\beta$, the two inner ones have vertical component $-\sin\delta$, and their consecutive angles are $\alpha$. Reflection in the symmetry axis exchanges $L,K$ and $R,S$. We choose the hand of the central apex tile as in G2 and G3, with $cR,bS$. To see that the apex has three $\alpha$ sectors, first note that $\delta/\pi$ is irrational. Otherwise $r=w+w^{-1}$ would be a rational algebraic integer strictly between 0 and 1. If the corner counts are $(x,y,z)$, comparing coefficients of $\pi,\delta$ in $x\alpha+y\beta+z\gamma=3\alpha$ gives $x-y+z=3$ and $-2x+3y-z=-6$. Thus $y+z=0$ and $x=3$.

The two lists of side vectors, up to a common signed power of $w$ and cyclic shift, are

$$
(bw^2,c,aw^3),\qquad (bw,a,cw^3).
$$

Each sums to zero by $w+w^{-1}=r$ and has the required three lengths. Both have the same positive signed orientation as ordered boundary vectors, and their length orders are opposite, so they include both hands by side-side-side congruence. A path between generic interior points can avoid the finite vertex set and cross edges transversally. Positive-length contacts therefore connect the tiles even in the presence of T-junctions. Starting from a horizontal boundary edge, the two lists propagate the direction convention $\pm w^j$ to every edge. The unoriented exponent $j$ is unique by irrationality.

If $j$ is the lower exponent of a tile, its $a,c$ edges have exponents $j,j+3$ in some order and its $b$ edge has exponent $j+1$ or $j+2$. The exterior exponents are $-3,0,3$. Equalities refer to whole tile sides, including those whose opposite bank is subdivided.

## 3. A bound on the direction of every possible drop

G1 at $M=2$ gives $2b\ge f^2$. Equality is impossible for a rational $r$. Equality $r=g$ is likewise impossible. For contradiction assume

$$
g<r<1/\sqrt2.
$$

In particular $3e>f$ and $2e>f$. We may apply G3. In our hand it gives the standard grid on the triangle with vertices $T,T+fp,T+fq$, where

$$
p=cL,\qquad q=bR,\qquad q-p=a
$$

and $T=0$ or $T=(fc-ja)L$ for an integer $0\le j\le e$. The vector identity follows by $w+w^{-1}=r$. In both cases $T,T+fp$ belong to the exterior leg. The triangle lies in the target by G3. Its geometry can also be checked directly. The third vertex is horizontally $fa$ to the right of $T+fp$. Writing $T+fp=sL$ gives $fc\le s\le 2fc$. At this height the horizontal width of the target is $2s\cos\beta\ge 2fc\cos\beta=eP>fa$. Convexity gives containment. In coordinates with basis $p,q$ the grid consists of the triangle $\{(i,t):i,t\ge0,\ i+t\le f\}$ subdivided by integer levels of $i,t,i+t$. These lines give disjoint interiors and full coverage. Every cell has edge lengths $|p|=c,|q|=b,|q-p|=a$, with $f(f+1)/2$ up cells and $f(f-1)/2$ down cells. The substantive content of G3 is that **these cells occur in the assumed tiling**.

Here is the precise use of G4. Group owners of full $a,c$ sides on each interior block, including owners on the same bank. Join the exterior owners separately in each residue class modulo three. In the exterior class $0$ the exceptional lower indices are the progression from $-3$ inclusive to $3$ exclusive in steps of three, namely $-3,0$. In G4, Sections 2–4, the component progressions split into parts. The cover uses intervals of weight $1+\lceil\mathrm{length}/3\rceil$. In the induction, a part increases the weight by at most one over the child contributions. Each part containing an exception can use one exceptional unit. Each remaining nonempty part contains at least $2b$ of its **own** tiles and these sets are disjoint across the charged units. No component without an exterior exception gets a free unit.

Every cell of the forced grid has lower index $-3$, or $0$ after the opposite reflection. It belongs to the exterior owner component. Indeed, fix the $p$ index $i$ and start with the up cell at $T+ip$, which owns an exterior $c$ side. The down cell next to it shares its $a$ side, then shares a $c$ side with the next up cell in the $q$ direction. Iterating along the strip reaches each cell, for every $0\le i<f$. These are whole positive contacts. This is also the grid argument in AXIS_CLUSTERS, Section 4. A cut separates distinct indices of a progression and cannot divide a single index of a component. Consequently all these $f^2$ tiles lie in an exceptional part. None is available to the other parts. The interval weight is at most

$$
T_* = 2+\left\lfloor\frac{4P-f^2}{2b}\right\rfloor
    = 2+\left\lfloor\frac{11-4r^2}{2(1-r^2)}\right\rfloor .
$$

Discard intervals containing no actual lower index. With $m$ intervals left the sum of their lengths is at most $3(T_*-m)$. Every uncovered gap has length at most three by positive-contact connectivity, since adjacent tiles have a shared side exponent and lower indices at distance at most three. There are at most $m-1$ gaps. Thus the span of lower indices is at most $3T_*-3$ and the span of **all** edge exponents is at most $3T_*$. Since both $-3$ and $3$ occur, every side exponent $k$ satisfies $|k|\le3T_*-3$.

For $r\le 16/25$ we have $12r^2<5$, giving $T_*\le9$. For $r<1/\sqrt2$ the fraction in the floor is strictly less than 9 and $T_*\le10$. Hence it suffices to use

$$
J=24\quad(r\le16/25),\qquad J=27\quad(r>16/25).
$$

At the shared endpoint one may also use the larger cap.

## 4. From one apex-walk vertex to a height identity

Apply G2 in its strict range $g<r<1/\sqrt2$. Put $B_*=\lfloor2b/f\rfloor$. The apex walk reaches a tile vertex

$$
Z=fcA+tcB,\qquad \{A,B\}=\{R,S\},\qquad
0\le t\le B_*-f,\quad t\in\mathbb Z .
$$

The walk in the cited proof is extended by whole $c$ sides, allowing a turn and either order of the two axes. We use only the displayed endpoint. In particular we do not apply the small-height assumption used earlier in BAND, Section 4, to this different range. We also do not assume any particular run of $f$ consecutive edges. Here $f>2$. The quantity $2b/f$ is nonintegral since $\gcd(b,f)=1$ and $f$ does not divide 2. The cone of $R,S$ lies strictly inside the apex away from its origin. Since $f+t\le B_*<2b/f$, the vertex $Z$ is interior.

Measure vertical distances in units of $c\sin\delta$. The drop from the apex to $Z$ is $f+t$ for either order. With $D(X)=1-2X^2$, the remaining positive height at $Z$ is

$$
\frac{2fb}{c}-(f+t)= fD(r)-t.
$$

**Whole-side descent.** From $Z$ we can reach the base along whole tile sides without increasing height. At an interior tile vertex, take a small disk excluding nonincident tiles, possible by finiteness and closedness. The incident sectors cover it without interior overlap. An incident tile having the point in its interior is impossible because another tile has a corner there. If no edge passes straight through, consecutive corner rays leave gaps strictly smaller than $\pi$. There is a descending ray and it starts a whole side. Otherwise one through-edge occupies a straight sector. Two such sectors cannot coexist with a positive corner. On the opposite side of the line, the first and last corner rays are opposite rays along that line. Both start whole sides, so one goes down unless the line is horizontal. In that case take the rightward one. This argument works at a vertex of a T even when it divides a longer side of another tile.

Following the chosen side to its actual endpoint decreases $(y,-x)$ lexicographically. We may pass over other vertices on the opposite bank. There are finitely many endpoints and the order is strict, so the walk reaches the boundary. A boundary leg is covered by whole sides. Indeed containment in the supporting half-plane makes any tile intersection with the line a point or a side. Finiteness and closure give full coverage by the side segments. They cannot overlap in relative interiors, since both tiles would occupy the same adjacent half-disk. For the same reason a corner of another tile cannot lie strictly inside one of these exterior segments. Thus, if the boundary contact is on a leg, follow whole exterior sides to the foot. All such steps decrease height. At a base contact stop.

**Encoding the drops.** Use the monic sequence
$$
U_0=0,\qquad U_1=1,\qquad U_{j+1}=XU_j-U_{j-1},\qquad U_{-1}=-1.
$$
Then $U_j(r)=\sin(j\delta)/\sin\delta$. For a side length divided by $c$ the three possibilities are

$$
h_c(X)=1,\qquad h_a(X)=X,\qquad h_b(X)=1-X^2.
$$

For a side with oriented unit vector $\epsilon w^k$, $\epsilon\in\{-1,1\}$, its normalized drop is $\epsilon h(r)\sin(k\delta)/\sin\delta$. If $k=0$ it contributes zero and is omitted. Otherwise put $j=|k|$ and $F=hU_j$. Both signs of $k$ are covered, since $U_{-j}(r)=-U_j(r)$ in this sine identity. The step is descending, so its contribution is $\sigma F(r)=|F(r)|$ with $\sigma=\epsilon\operatorname{sgn}(k)$. Irrationality rules out an unseen horizontal step for $k\ne0$. By Section 3, $1\le j\le J$.

Finally **add $t$ formal unit contributions** $F=U_1=1$, each with positive sign. This simply adds $t$ to the displayed height of $Z$. These terms need no extra geometric edges. We obtain a nonempty list, repetitions allowed, with

$$
\sum_s |F_s(r)|=\sum_s\sigma_s F_s(r)= fD(r)>0,\qquad
F_s\in\mathcal F_J=\{U_j,XU_j,(1-X^2)U_j:1\le j\le J\}. \tag{1}
$$

Only necessity is used. There is no converse asserting that a list of positive drops builds a tiling.

## 5. The arithmetic height lemma

**Lemma B.** Let $r=e/f$ in lowest terms be rational with $g<r<1/\sqrt2$. With $J$ as in Section 3, no finite list from $\mathcal F_J$ satisfies (1).

We first isolate the two algebraic steps. Let $(\eta_k)_{k\ge1}$ be any finitely supported integer sequence with $\eta_1=1$. The table below supplies one sequence for each interval. At fixed $r$, define

$$
V_0=V_1=0,\qquad V_{k+1}=rV_k-V_{k-1}+\eta_k\quad(k\ge1).
$$

There is a unique rational-linear functional $\mathcal L$ on $\mathbb Q[X]$ with $\mathcal L(U_k)=V_k$ for $k\ge1$. Indeed $U_k$ for $k\ge1$ have degrees $k-1$ and leading coefficient one. Subtracting the top term in this basis inductively proves they also form a $\mathbb Z$-basis of $\mathbb Z[X]$.

**Integrality.** For every $k\ge1$ the recurrence, including $U_0=0$ at $k=1$, gives
$$
\mathcal L((X-r)U_k)=V_{k+1}+V_{k-1}-rV_k=\eta_k.
$$
If $A\in\mathbb Z[X]$ vanishes at $e/f$, then $A=(fX-e)B$ with $B\in\mathbb Z[X]$. For an elementary proof, if $A$ has degree $n\ge1$ and leading coefficient $a_n$, multiplying by $f^n$ and reducing modulo $f$ shows $f\mid a_ne^n$. Thus $f\mid a_n$. Subtract $(a_n/f)X^{n-1}(fX-e)$ and iterate on smaller degree. A constant vanishing at $r$ is zero. Expanding $B$ in the integral basis now yields
$$
\mathcal L(A)/f\in\mathbb Z. \tag{2}
$$

Apply (2) to $A=\sum_s \sigma_s F_s-fD$. As $-D=U_1+2U_3$, $V_2=1$ and $V_3=r+\eta_2$, subtracting $2\eta_2$ from the integer in (2) gives an integer
$$
m=2r+\frac1f\sum_s\sigma_s\mathcal L(F_s).
$$

**Strict separation.** For the sequence chosen in Section 6, every $F\in\mathcal F_J$ satisfies
$$
1<2r+D(r)\frac{\mathcal L(F)}{F(r)}<2. \tag{3}
$$
By (1), $\lambda_s=|F_s(r)|/(fD(r))$ are positive and sum to one. The definition of $\sigma_s$ gives the exact identity
$$
m=\sum_s\lambda_s\left(2r+D(r)\frac{\mathcal L(F_s)}{F_s(r)}\right).
$$
The same functional works simultaneously for every term. Therefore $1<m<2$, contrary to integrality. This proves Lemma B once (3) is certified. Sections 2–4 and Lemma B give Theorem A.

## 6. The full certificate for (3)

Each endpoint in the table is divided by 10000. A signed entry $\pm k$ means $\eta_k=\pm1$ and every missing entry is zero. The six closed intervals are restricted to the strict domain $g<r<1/\sqrt2$. The lower grid endpoint is below $g$ since $6180(6180+10000)<10000^2$. The upper endpoint is above $1/\sqrt2$ since $2\cdot7080^2>10000^2$. Consecutive endpoints agree. At every common endpoint either neighboring certificate is sufficient.

| Row | Lower | Upper | $J$ | Signed indices |
|---:|---:|---:|---:|:---|
| 1 | 6180 | 6400 | 24 | 1, −2, −3, 4, −6, −9, 11, 14, −16, −19, 21 |
| 2 | 6400 | 6550 | 27 | 1, 4, −6, 7, −8 |
| 3 | 6550 | 6660 | 27 | 1, 4, −6, −9, 11, −17, 19, 22, −24 |
| 4 | 6660 | 6693 | 27 | 1, 4, −6, −9, 11, 15, 20 |
| 5 | 6693 | 6740 | 27 | 1, 4, −6, 17, −19, −22, 24 |
| 6 | 6740 | 7080 | 27 | 1, −17, 19, 22, −24 |

For symbolic computation define $V_k(X)$ by the recurrence with $X$ in place of $r$. The image $\mathcal L(F)$ is the value at $r$ of $W$, where
$$
\begin{array}{c|c}
 F&W\\ \hline
 U_j&V_j\\
 XU_j&V_{j-1}+V_{j+1}\\
 (1-X^2)U_j&-V_{j-2}-V_j-V_{j+2}
\end{array}
$$
with $V_{-1}=-V_1=0$. The third identity follows by applying the $U$ recurrence twice. At $j=1$ it uses $U_{-1}=-U_1$ and $XU_0=0$. There is no missing low-index term.

The following three polynomials must have the same nonzero sign at $r$:
$$
F,\qquad (2X-1)F+DW,\qquad (2-2X)F-DW. \tag{4}
$$
Dividing the last two by the first gives precisely the two positive gaps in (3), whichever sign $F(r)$ has. Conversely (3) implies the same signs since $F(r)\ne0$. This deals with both directions of the sign test.

For all three side types in row 5 at $j=23$, and in row 6 at $j=18$, first divide **all three** polynomials in (4) exactly by the common monic polynomial with the respective coefficient list in ascending powers
$$
(1,-6,-15,35,35,-56,-28,36,9,-10,-1,1),\qquad
(-3,0,9,0,-6,0,1).
$$
These divisors have no nonintegral rational roots. Their signs need not be constant, since they occur identically in all three members. Next remove every power of $X^2+X-1$ from each member separately. This factor is positive on our strict domain. No positivity claim outside that domain is needed.

For any resulting polynomial $H$ of degree $n$, with row endpoints $l,u$ as printed, form
$$
[10000(1+z)]^n\,H\!\left(\frac{l+uz}{10000(1+z)}\right).
$$
All $n+1$ integer coefficients are nonzero and share a sign, which agrees across each reduced triple. The substitution sweeps from the lower endpoint to the upper endpoint as $z$ increases from zero to infinity. The leading coefficient equals $10000^n H(u/10000)$ and certifies the upper endpoint, while the constant coefficient certifies the lower one. This is an exact finite proof of (3) on the required rationals, including every interior endpoint.

## 7. How to check the finite step

The [six integer sequences](certificates/certificado.json) and the [trace](certificates/signos.csv) are supplied. There are $3(24+5\cdot27)=477$ triples and 1431 polynomials. An exhaustive check loops over rows, $1\le j\le J$, the three side types, then the three members of (4). Compute each common division with remainder zero, remove only the allowed positive powers, substitute and check every coefficient. The result is a computer-assisted proof of the finite inequalities.

[signos.py](certificates/signos.py) implements the recurrences and polynomial Horner substitution. [contraste.py](certificates/contraste.py) independently uses the explicit coefficients of $U_j$, binomial expansion and the divided difference $(F(X)-F(r))/(X-r)$. Applying $U_k\mapsto\eta_k$ to that quotient gives $\mathcal L(F)$ because $\mathcal L(1)=0$. The implementations compare complete trace records. The controls in the first program reject 18 altered certificates. The separate [scope audit](audit.py) checks the index and endpoint coverage of the trace, including $k$ and $-k$ and both choices of $\epsilon$. It does not replace coefficient verification. See [the reproduction instructions](README.md#reproduction).
