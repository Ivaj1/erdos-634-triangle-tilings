# From the prescribed triangle to 677 integers

**Ivaj · Research note for review · 28 December 2026**

This chapter gives a proof for the exact list in [the archived table](../data/without_prior_verdict.csv). We derive the scale and small-scale arguments used here. They include versions of Bonfioli's side-run results and Paliy's two-character reductions. The general classification and rationality theorems below remain external. For clarity, the self-contained result of the geometric chapters is the restriction on a **prescribed pair**. The assertion on arbitrary triangular dissections uses those broader results as well.

## 1. General inputs and the exhaustive shapes

Use the following external results in their necessary direction. No conclusion about the existence of a tiling from its parameter row is assumed.

* For similar tiles the possible counts are squares, sums of two squares or three times a square, by Snover, Waiveris and Williams as stated in [Beeson, Theorem 2.1](https://arxiv.org/html/1206.1974v7). For tiles with all angles commensurable with $\pi$ use the classical cases in [Beeson, Theorem 3 and Table 3](https://arxiv.org/html/1811.09723v5). A nonsimilar right-tile case with incommensurable angles has isosceles target by the classification below. Use [Beeson, Theorem 7.10](https://arxiv.org/html/1206.1974v7) for the right-tile counts. All these counts are contained in
$$
 \{x^2+y^2:x,y\ge0\}\ \cup\ \{3x^2,6x^2:x\ge1\}
$$
for integer parameters, since $2(x^2+y^2)=(x+y)^2+(x-y)^2$.
* Use Laczkovich's angular classification in [Beeson and Zhang, Table 1](https://arxiv.org/html/2604.01314v1) and [Beeson, Table 1 and Theorem 3.1](https://arxiv.org/html/1206.1974v7) for its isosceles specialization. For a nonsimilar nonright tile whose angles are not all commensurable with $\pi$, use [Beeson and Zhang, Theorem 1.2](https://arxiv.org/html/2604.01314v1) for commensurability of side lengths. These are results about congruent dissections with reflections and unequal contacts permitted.

The angular source is [M. Laczkovich, *Tilings of triangles*, Discrete Mathematics 140 (1995), 79–94](https://doi.org/10.1016/0012-365X(93)E0176-5), in particular Theorem 4.1 as tabulated above. The classification of similar dissections applies in the necessary direction since congruent tiles are similar. The isosceles specialization in Beeson excludes the equilateral target, as required here. In the $3\alpha+2\beta=\pi$ case a corner of size $\pi/3$ would require coefficients $(1,2/3)$ in the irrational angle basis, impossible.

For clarity about the rationality input, the cited Beeson–Zhang version is a public preprint. Its Theorem 1.1 covers **all** nonsimilar targets with $\gamma=2\pi/3$ and incommensurable angles, even though its summary Table 5 displays only two of these targets. It gives a separate proof for this case and discusses a gap in an older proof. For the other rows see also the equilateral $\pi/3$ entry of Table 5, [Beeson, Theorem 10.7](https://arxiv.org/html/1206.1974v7) for $\gamma=2\alpha$, and [Beeson, Theorem 9](https://arxiv.org/html/1206.2229v6) for the five $3\alpha+2\beta=\pi$ shapes. The theorem numbers refer to the linked versions. These sources state the results independently of Paliy's reduction. We use them as external theorems and do not certify their proofs.

For the remaining cases take primitive integer tile sides, opposite angles $\alpha,\beta,\gamma$. The target sides are integers because the exterior consists of whole tile edges. A target in primitive integer proportions has integral multiplier by Bézout. Here are the possible shapes after relabelling.

1. $3\alpha+2\beta=\pi$. The target angle triples are $(\beta,2\alpha,\alpha+\beta)$, $(\beta,\beta,3\alpha)$, $(\alpha+\beta,\alpha+\beta,\alpha)$, $(\alpha,\alpha,\alpha+2\beta)$ or $(\alpha,2\alpha,2\beta)$.
2. $\gamma=2\alpha$ and the target angles are $(\alpha,\alpha,\pi-2\alpha)$.
3. $\gamma=\pi/3$ with equilateral target, or $\gamma=2\pi/3$ with one of the six targets in §3.

Throughout the angle not fixed by a rational multiple of $\pi$ in each parametrization is irrational as a multiple of $\pi$. The sides in each displayed triple may be permuted when identifying a target. We will specify the locations used in each local argument.

## 2. Scales in the first two groups

Here is the two-character device. A directed edge has an argument of the form $n\theta+j\pi$, or $n\theta+j\pi/3$ in §3, with $\theta/\pi$ irrational. The characters send $z=\exp(i\theta)$ to $1$ and $-1$ respectively and send the finite-order generator $-1$ or $\exp(i\pi/3)$ to $-1$ in both. Thus both send reversal to minus one. These are well defined since $n$ and the parity of $j$ are unique. All tile edges lie in the group after rotating an exterior edge to the horizontal. This follows by propagation across the connected positive-contact graph and the angle formulas. Apply each character to the direction of each oriented boundary edge, multiply by length, and sum. Split internal sides at every vertex. Opposite subsegments cancel. Rotation multiplies each of the two values for a reference tile by a sign. Reflection, with traversal reversed to restore orientation, also only changes signs. The ratios $U,V$ of the target sums to the respective nonzero tile sums are therefore integers congruent to the number of tiles modulo two. Their half-sum and half-difference are integers.

**First group.** The sine rule gives $a^2=c(c-b)$. Write $a/c=e/f$ in lowest terms. The primitive tile is $a=ef,b=f^2-e^2,c=f^2$, $0<e<f$. Put $Q=b+c$, $P=b+2c$. The five rows, in the order of §1, have the following target sides and counts for some positive integer $t$.

| Name | Sides divided by $t$ | Count divided by $t^2$ |
|---|---|---:|
| W | $fb,eQ,fc$ | $Q$ |
| beta | $fc,fc,eP$ | $P$ |
| theta | $fb,fb,eb$ | $b$ |
| alpha | $bc,bc,bQ$ | $bQ$ |
| scalene | $c^2,cQ,bP$ | $QP$ |

The ratios follow from the sine law using $2\cos\alpha=Q/c$, $2\cos\beta=eP/f^3$ and $\sin(\alpha+\beta)=\sin\gamma$. Areas give the final column. The W and beta triples have gcd one since $eQ,eP$ are each coprime to $f$. For the last row $bP$ is coprime to $c$. Hence their multipliers are integral.

Take $\theta=\gamma$ so $2\cos\gamma=-e/f$. The formal tile boundary $c+bz^2-az^3$ gives $Q-a=(f-e)(2f+e)$ and $Q+a=(f+e)(2f-e)$. A boundary expression denotes the three signed direction vectors summing to zero at the actual complex $z$. Its evaluation at $1,-1$ computes the two signed sums. Reversing a traversal or reflecting the entire configuration preserves integrality and parity.

For theta with sides $\lambda(f,f,e)$ the boundary $\lambda(e+fz+fz^{-1})$ gives
$$
 U=\lambda/(f-e),\qquad V=-\lambda/(f+e).
$$
The two half-combinations give $\lambda e/b,\lambda f/b$ up to sign, hence $b\mid\lambda$. For alpha with sides $\lambda(c,c,Q)$ use $\lambda(Q+cz^2+cz^{-2})$. The two quotients are $\lambda(2f-e)/(f-e)$ and $\lambda(2f+e)/(f+e)$. Their half-difference is $\lambda ef/b$, forcing $b\mid\lambda$ since $\gcd(ef,b)=1$. This gives the asserted integral scales, including when $b$ is even.

**Second group.** Here $3\alpha+\beta=\pi$, with $2\cos\alpha=f/e$ in lowest terms and $e<f<2e$. The primitive sides by the sine law are
$$
 a=e^2,\qquad b=f^2-e^2,\qquad c=ef .
$$
Take $\theta=\alpha$. The tile $c+az^3-bz$ gives $(2e-f)(e+f)$ and $(2e+f)(f-e)$. The target $\lambda(e,e,f)$ has boundary $\lambda(f-ez-ez^{-1})$. The quotients are $-\lambda/(f+e)$ and $\lambda/(f-e)$, so $b\mid\lambda$ as above. Thus the target is $t(eb,eb,fb)$ and the count is $bt^2$ with $t$ integral.

## 3. The remaining angle families

Write the primitive tile as $u,v,h$ with $h^2=u^2\pm uv+v^2$, where the minus sign gives $\gamma=\pi/3$ and the plus sign $\gamma=2\pi/3$. The three sides are pairwise coprime by the norm identity. In the plus case $3\nmid h$, since otherwise $u\equiv v\bmod3$ and the norm would be $3v^2\bmod9$ with $3\nmid v$. Consequently $h$ is coprime to $2u+v,u+2v,u+v$ by substitution in the norm.

| Name | Target angles | Sides divided by $t$ | Count divided by $t^2$ |
|---|---|---|---:|
| E60, E120 | equilateral | $uv,uv,uv$ | $uv$ |
| F1 | $\alpha,\alpha+\beta,\alpha+2\beta$ | $uv,vh,v(u+v)$ | $v(u+v)$ |
| I120 | $\alpha,\alpha,\pi-2\alpha$ | $vh,vh,v(u+2v)$ | $v(u+2v)$ |
| F2 | $2\alpha,2\beta,\alpha+\beta$ | $u(u+2v),v(2u+v),h^2$ | $(u+2v)(2u+v)$ |
| F3 | $\alpha,2\alpha,3\beta$ | $h^2,h(u+2v),3v(u+v)$ | $3(u+2v)(u+v)$ |
| F4 | $\alpha,2\beta,2\alpha+\beta$ | $uh,v(2u+v),h(u+v)$ | $(2u+v)(u+v)$ |

Only the first row uses the minus norm, in its E60 instance. Both orders of $u,v$ are considered. The ratios follow by expanding the sines using $\alpha+\beta=\pi/3$ in the plus case, $2\cos\alpha=(u+2v)/h$ and $2\cos\beta=(2u+v)/h$. For example $\sin(3\beta)/\sin\alpha=(v/u)((2u+v)^2/h^2-1)=3v(u+v)/h^2$. The last three triples are primitive by the gcd facts above. The count formulas follow by area, equivalently by $16\Delta^2=2\sum_{\rm cyc}x^2y^2-\sum x^4$ for sides $x,y,z$.

For the first three rows put $z=\exp(i\alpha),\omega=\exp(i\pi/3)$ and use the two characters of §2. The tile boundary $h+uz\omega^j-vz$ uses $j=1$ or $2$ according to $\gamma$. For the plus norm its sums are $h+u-v,h-u+v$, product $3uv$. For the minus norm they are $h-u-v,h+u+v$, product $-3uv$. An equilateral target of side $S$ gives $3S$ in each character. The half-sum or half-difference thus gives $Sh/(uv)$ or $S(u+v)/(uv)$ up to sign. Hence $uv\mid S$.

For F1 take boundary $\lambda(u+v+u\omega^2-hz)$ and for I120 take $\lambda(u+2v-hz-hz^{-1})$. The respective pairs of quotients are
$$
 \left(\lambda\frac{h-u}{v},\lambda\frac{h+u}{v}\right),\qquad
 \left(\lambda\frac{h-u-v}{v},\lambda\frac{h+u+v}{v}\right).
$$
Here the proportions before extracting the factor $v$ are primitive by coprimality, so $\lambda$ is an integer. The half-differences yield $v\mid\lambda$. This completes all the scale proofs.

## 4. One side argument for the small scales

We give the local proof because the table of possible counts alone cannot remove the other representations of a given $N$. This argument draws on the Beeson–Roșu and Bonfioli stopped-run method and Paliy's mirror rule. It is independent of the apex prefix.

In this section **do not assume** $r>g$. For the first group assume simply $0<e<f$. The angles have the same linear relations as in the prefix proof. For the double-angle group the relations are $\pi=3\alpha+\beta$, $\gamma=2\alpha$. In either case a straight junction can have at most one $\gamma$ because the coefficient of $\alpha$ in a straight angle is three. Use the letter convention of the prefix proof, with each group's own sides. Let $p=f$ for the first group and $p=e$ for the double-angle group.

For $0<j<p$ a whole cover of $ja$ or $jb$ is pure. A cover of $jc$ contains no $b$ and is pure $c$ when also $j<e$. To check both at once put $a=pe$, $b=f^2-e^2$, $c=pf$. The count of $b$ in a cover of $jb$ is $j\bmod p$, proving the first $b$ assertion. For $ja$ or $jc$ that count is $hp$. Dividing by $p$ gives the same equations as in the prefix proof. For $ja$ one gets $j=x+tf-he,\ te=hf+z$ for the other counts $x,z$. For $jc$ one gets $x=he+tf,\ j=z+hf+te$. In either case $h>0$ would give $j\ge f$. With $h=0$ the assertions follow.

We will use these three local consequences with the following precise adaptations of the prefix proof.

1. **A transverse non-$b$ start or transverse boundary forces a match** for a run of $k<p$ letters $C_1$ whenever its terminal slant is clamped on an interior line. In fact a non-$b$ opponent gives the prescribed transverse straddles by purity. Rule D of the prefix proof applies, as does its version on a boundary long enough for all supplied steps. The proof only uses the purity just shown, the exclusion of two $\gamma$ angles in a straight sector, and that $\alpha+\beta$ cannot contain a $\gamma$ with a fillable remainder. These follow by coefficients in both groups. At the lower end of a shortened row a standard match leaves exactly $\alpha$ up to the forward ray. At the reflected alternative the upper terminal standard match would have to fit its $\gamma$ into $\alpha+\beta$, impossible in either group. This justifies the application even when the double-angle $\gamma$ is acute.
2. **Short elementary starts of the first group** have the clamped matching rule through width $e$ by Rule S, also when $\alpha<\beta$. In the only gap comparison in that proof, a $\gamma$ inside $\alpha+2\beta$ would leave $\beta-\alpha$, which cannot be a nonnegative integer combination of the tile angles by irrationality in either order. For an exterior terminal slant along a side of the target extending beyond all the tested diagonal steps, use the same obstruction argument with an exterior straight sector at each diagonal point. Indeed each supplied slant stays on that line. On shortening, the right end of the upper wall has exactly the same straight sector and the remaining $\beta$. At width one an elementary start would have a transverse wall, transverse straddle or two $\gamma$ angles at a point of that exterior side. None can coexist with the exterior straight sector on a different line. A shift at a transverse wall or straddle has the remaining prescribed transverse tests and a mirror shift gives an elementary start as before. This proves the exterior version used below.
3. **A mirror at a $2\alpha$ corner** of the first group with $2e>f$ gives the clamped matching rule through width $f-1$ when its other $c$ is on an exterior side of length greater than $(f-1)c$. Here is the needed argument in detail. For shorter widths through $e$ use item 2. At a greater width $k$, assume a diagonal obstruction. Earlier internal junctions match by shorter prefixes. After an internal reflection the remaining suffix starts with an $\alpha$ neighbor at its transverse $b$, hence either a non-$b$ opponent or another mirror. In the mirror case the next intervening $\alpha$ opposes its $c$ by a $b$ or by a $c$ whose transverse $b$ is opposed by the $c$ of the reflected match. This supplies the elementary transposed test of the prefix proof. It uses only a straight wall or a far matching bank and the preceding purity properties. Its angle comparisons use the unfillable difference $\alpha-\beta$. In particular it works in either order of $\alpha,\beta$. Thus the shorter suffix is supported anew.

   If all internal matches are standard, the upper wall has width $(k-1)c$, clamped by the two $\gamma$ angles on the left and the obstructing straddle on the right. Its cover has no $b$. At the left the two $\gamma$ angles and the down cell's $\beta$ leave $\gamma$. A first $\gamma$ would put $b$ against the preceding mirror slant and a first $\beta$ would leave $2\alpha$ there. Each contradicts the elementary transposed test on the column of mirrors. The original mirror has its $c$ on the exterior. At a reset the preceding paragraph supplies the test through all needed indices, at most $f-1-e<e$. The upper cover therefore begins with $C_1$, with either a non-$b$ opponent at its new $b$ or one more mirror. Any initial $C_1$ run that ends internally must match by the shorter-width assertion, forcing $\alpha$ next and hence another $C_1$, since no $b$ occurs. The complete row continues the obstructed diagonal. This contradicts the assertion for the shorter row. Formally induct on the current width allowing $i$ preceding mirror shifts with $i+k\le f-1$. The transposed test is called at $i+1$ only for $k>e$, so $i+1\le f-1-e$. Taking a suffix after an internal reflection resets $i$ to zero. This proves item 3.

### A stopped block

On a target side call a maximal block of $c$ sides stopped at a given end if it meets a target corner or the adjacent non-$c$ side shows $\gamma$ there. Suppose no target corner on this side contains $\gamma$. There is a block stopped at both ends. Indeed each non-$c$ side presents $\gamma$ at one end. In a stretch of these sides, a right-end $\gamma$ forces the next $\gamma$ to the right. Thus each stretch has a $\gamma$ at one of its outside ends. The whole side cannot consist of such a stretch. With $s$ blocks of $c$ sides there are $s+1$ gaps, including the possibly empty gaps at the target corners. Each gap stops at least one different block end, proving the assertion.

We will apply the observation where corners on the chosen side are among $\beta,\alpha+\beta,\alpha$ or a $2\alpha$ corner with the mirror support in item 3. In the double-angle case the only corner types used are $\alpha,\alpha+\beta$. We claim that the side has a **consecutive run in one orientation** of at least $p$ copies of $c$.

Take a doubly stopped block. If there is a $C_2 C_1$ junction, the gap between the two $\alpha$ angles is $\alpha+2\beta$ or $\alpha+\beta$ in the respective groups. It contains one $\alpha$ and two or one $\beta$ angles. At least one end has a $\beta$ tile against the corresponding transverse $b$. Read away from the junction on that side, reversing the reading direction if necessary. The resulting $C_1$ run has a non-$b$ opponent at its transverse start.

If no such junction occurs, the word is $C_1^h C_2^k$. Read from an end with a nonempty forward run. That end starts at $\alpha$. A preceding $\gamma$ leaves a $\beta$ neighbor. At an $\alpha+\beta$ corner the other angle is $\beta$. At a single $\alpha$ corner the transverse line is exterior. In the double-angle application below its available length is $tfb>(e-1)b$. At a $2\alpha$ corner the other tile presents $\alpha$ and gives either a non-$b$ opponent or the supported mirror. A $\beta$ corner cannot supply this start.

In either construction follow the maximal run in the chosen direction. If its length were below $p$, items 1 or 3 force a match at its terminal slant. Indeed at an internal junction the wall continues. At a target corner the terminal $\beta$ can only occur in a $\beta$ or $\alpha+\beta$ corner. In the latter the remaining $\alpha$ puts a non-$a$ against the slant. At a single $\beta$ corner the slant is exterior. In that case the proof of Rule D again contradicts the exterior diagonal obstruction by the same shortening, since a transverse straddle or transverse exterior wall cannot meet the outside straight sector on that diagonal. For this application the diagonal side extends beyond $(p-1)a$ since every single $\beta$ corner used below is on a base with adjacent side $2fc$. Item 3 is used only on the W side ending at $\alpha+\beta$, never at a $\beta$ end.

An internal match forces an $\alpha$ start on the following edge. This is impossible at the next $C_2$ or the stopped end showing $\gamma$. The corner alternatives have just been excluded. Thus the run has at least $p$ sides. In using the exterior argument, it is enough that the straight side contains all prospective diagonal endpoints in its relative interior. The angle and purity proof of Rule D with a prescribed straight exterior sector then works verbatim at each shortening.

## 5. Exclusions for $t=1,2$

**Theta.** The chosen side is the base $teb$ between the two $\alpha+\beta$ corners. It has at least $f$ copies of $c$. Thus
$$
 teb=xa+yb+zc,\qquad z\ge f.
$$
Since $b$ is coprime to $f$, $xe+zf=jb$. This is at least $f^2>b$, so $j\ge2$ and $te=y+jf\ge2f$, impossible.

**Double angle.** There is one $\alpha$ tile at each foot and an $\alpha$ and a $\beta$ at the apex by the angle relations. On the leg having $\alpha$ at both ends a $b$ side must occur. Otherwise each side is $a$ or $c$ and shows $\beta$ at one endpoint. The straight junctions have only one $\beta$ each, so $k$ edges would require $k$ distinct interior junctions. Write $teb=xa+yb+zc$ on this leg. Reduction modulo $e$ gives $e\mid y$. Thus $y\ge e$ and $xe+zf=jb$ with $j=t-y/e\le1$. If $j=0$ then $z=0$, impossible. If $j=1$, reduction modulo $f$ gives $x\equiv-e\bmod f$, hence $x\ge f-e$ and $z\le f-e<e$. This contradicts the $e$ copies of $c$ forced in §4.

**W at two.** If $2e<f$, use the side $2eQ$ between the $\beta$ and $\alpha+\beta$ corners. It has $z\ge f$ copies of $c$. Its $b$ count $y$ satisfies $y\equiv2e\bmod f$, so $y\ge2e$. This leaves at most $2ec$ for the other edges, impossible. If $2e>f$, use instead the side $2fb$ between the $2\alpha$ and $\alpha+\beta$ corners. The other leg at $2\alpha$ is $2fc$, as required for the mirror support. Here $y\equiv0\bmod f$ and $z\ge f$. A positive $y$ would leave at most $fb<fc$, so $y=0$. Then $xe+zf=2b$ and $x\equiv-2e\bmod f$. Hence $x\ge2(f-e)$, giving $z\le2(f-e)<f$. Equality $2e=f$ forces $(e,f)=(1,2)$ and $N=28$, absent from the list.

**Beta at two, lower band.** Suppose $3e<f$. On the base $2eP$ both corners are single $\beta$ and the other sides have length $2fc$. By §4 the base has $f$ consecutive $c$ sides of one orientation. Write its counts as $x,y,z$. Since $y\equiv2e\bmod f$, $y\ge2e$ and $z\le4e$. Thus $4e\ge f$. If $y\ge2e+f$, the remaining room after $2eb+fc$ would have to hold $fb$. But $(4e-f)c<ec<fb$. Hence $y=2e$. Now $xa+zc=4ec$ implies $f\mid x$. A positive $x$ would give $z\le3e<f$. Therefore the base contains exactly $4e$ copies of $c$, $2e$ copies of $b$ and no $a$.

From **each** foot the boundary starts with $C_2$ because the corner is $\beta$. Let its initial $C_2$ run have length $j$. If $j\le e$, at its end the next letter is $C_1,B_1$ or $B_2$. The old $\alpha$ and new $\alpha$ or $\gamma$ leave $\alpha+2\beta$ or $\beta$. In neither gap is a $\gamma$ neighbor possible, since in the first case the remainder would be $\beta-\alpha$. Reverse the initial run. Its transverse $b$ now has an $\alpha$ or $\beta$ neighbor, so item 2 of §4 applies. Its last slant from the foot lies on the exterior leg, of length $2fc>ja$. This is the prohibited exterior diagonal obstruction. Therefore both end runs have length at least $e+1$. They are distinct since a $b$ occurs and have opposite orientations when read in one direction. The run of length at least $f$ in one orientation misses at least one of them. Hence $4e\ge f+e+1$, a contradiction.

This proves directly the small-scale tests needed for this list. The arguments reprove instances of earlier results and make no priority claim. In particular the test with the two end runs addresses the same lower band as Bonfioli's formal band theorem.

## 6. Exact finite application

Use the 677 archived numbers, in the file identified above. The script [check.py](check.py) reads those integers, verifies $N=4d$ with $d>6$ squarefree by trial division through $\lfloor\sqrt d\rfloor$, and excludes the classical set directly. Thus $t^2\mid N$ implies $t=1$ or $2$. For each scale put $C=N/t^2$. The following inversion is exhaustive.

* For W and beta scan $2\le f\le\sqrt{C/(k-1)}$, $k=2,3$, testing whether $kf^2-C=e^2$ with $0<e<f$ and coprimality.
* For theta and double angle factor $C=xy$ with $x<y$ and recover $e=(y-x)/2$, $f=(y+x)/2$, testing parity and coprimality and, for double angle, $f<2e$.
* For alpha and scalene use respectively $(x,y)=(b,Q),(Q,P)$. Then $f^2=y-x$ and $e^2=y-2x,2y-3x$ respectively.
* For the norm rows enumerate both orders of all factor pairs $xy=C$. For E60 and E120 take $(u,v)=(x,y)$. For F1 and I120 take $v=x$, $u=y-x$ or $y-2x$. For F2 use $u=(2y-x)/3,v=(2x-y)/3$. For F3 take $3\mid x$ and $u=2y-x/3,v=x/3-y$. For F4 take $u=x-y,v=2y-x$. Test integrality, positivity, coprimality and the corresponding square norm.

These operations give [the 4,637 rows](scope.csv) before reading any previous rejection labels. Each is checked against the derived tests, and the whole key set is then compared with the older list. There are no arithmetic representations in the last nine families (alpha, scalene and the seven norm rows).

| Branch | Scale one | Scale two | Exclusion |
|---|---:|---:|---|
| Theta | 672 | 1,053 | Base run |
| Double angle | 631 | 1,008 | Leg run |
| W | 0 | 198 | 86 below half, 112 above |
| Beta | 0 | 1,075 | See below |
| Total | 1,303 | 3,334 | 4,637 |

For beta, 161 have $4e<f$ and another 28 have $3e<f\le4e$. The base arguments remove them. The remaining 886 have $e^2+ef>f^2$. In 176 the prefix of length $f$ would exceed the base depth. In the other 710 the endpoint would violate the height obstruction, with 398 using cap 24 and 312 using cap 27. Each of the 677 numbers has one main pair using the height obstruction, 398 at cap 24 and 279 at cap 27. The 176 over-deep alternatives occur at 168 distinct numbers. Among the 677 counts there are 211 of the form $4p$, 71 of the form $12p$ for primes $p$, and 395 others. This accounts for every possibility, including alternatives of the same shape at the same count. The finite conclusion follows from the external general theorems of §1, the proofs here and the unchanged arithmetic certificate. A failure of a single prescribed pair is never used by itself as a verdict on an integer.

**Example.** At $N=3756=4\cdot939$ the only beta row has $(e,f)=(12,19)$ and $t=2$. Here $e^2+ef-f^2=11$, $2e^2<f^2$ and $25e\le16f$. Thus the prefix and cap 24 apply. Factoring $939=3\cdot313=1\cdot939$ gives $(155,158)$ and $(469,470)$ in both theta and double angle, all at $t=2$. Their two side arguments remove all four alternatives. This is the entire five-row calculation for this integer.

For a control on the area computations the program checks each of the thirteen squared area identities as a polynomial identity. After substituting $h^2=u^2\pm uv+v^2$ all terms are polynomials in $u,v$ of degree at most 16 in each variable. This bound follows from degree at most four for the target lengths or at most eight for their squares, and degree at most four for the count coefficient. Evaluation at all pairs in $\{1,\ldots,17\}^2$ suffices by applying the univariate root bound successively in each coordinate. This is an identity test with a degree proof. No sample of configurations is used to infer a tiling obstruction.

**Alpha inversion regression.** In the alpha row $x=b$, $y=Q=b+f^2$, hence $e^2=y-2x$. The historical sign $2x-y$ is wrong. The [public enumerator](../certificates/casos.py) already implements the correction from commit 7bfa1e1. The corrected inverse finds $(e,f)=(3,5)$ for $C=656$ and rejects $(1,2)$ for $C=45$. Neither version gives an alpha row on the 1,109 archived counts. An independent forward check can stop at $f^3\le C$ since $b\ge 2f-1$, $Q>f^2$. [check_alpha.py](check_alpha.py) checks this fact, equality of all 8,893 archived representation keys after correction, and the separate domain $12p\le10^6$ for primes $p\ge13$. For those primes the smaller factor of $mp$ for $m=3,12$ must divide $m$ since $p>m$. This correction changes none of the 677 conclusions.

## 7. Provenance and limits

The uniform arithmetic approach follows [Denis Paliy, uniform reduction §§1–4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/uniform-reduction/PROOF.md). The signed direction methods and side-run ideas have earlier sources. Compare Vico Bonfioli's [leg proof and Theorem F](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_primes_and_N200.tex#L551-L660), [theta base argument](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/lean/Erdos634/Draft/ThetaKill.lean), [W-gap theorem](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_v6_main.tex#L188-L246) and [lower band](https://github.com/ElVec1o/formalizing-triangle-tiling-in-lean/blob/b906d86efbb410078023806c94f97cbca04bc935/lean/Erdos634/Draft/LaczFormalMJFinal.lean). The proofs given here are restricted to the needs of the present list. They do not claim priority over those results or certify the external Lean projects.

The historical qualifier on the list is unchanged. The earlier search located no prior global verdict on the listed 677 numbers, including 28 with earlier records for a different beta pair. The 28 different-pair hits are a catalog comparison, whereas the 28 rows in the lower interval above are counted by a ratio test. The checker compares the exact triples $(N,e,f)$ and verifies that in this list the two sets agree. Bonfioli's exclusion of the single integer $N=668$ is separate. This chapter does not classify arbitrary integers or decide 6859.
