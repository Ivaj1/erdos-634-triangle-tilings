# From a forbidden beta instance to a forbidden integer

**Ivaj** · 28 December 2026 · Companion to [Theorem A](PROOF.md)

## 1. Exactly which implications are needed

Write $b=f^2-e^2$, $Q=2f^2-e^2$, $P=3f^2-e^2$ with $0<e<f$ and $\gcd(e,f)=1$. In a tiling the outer triangle and model tile can both vary. An exclusion of $T_2(e,f)$ with the prescribed tile only removes one representation.

The [uniform reduction, Sections 1–4](REFERENCES.md#count-reduction) supplies the following implication from a dissection. Outside the classical counts, at least one row below occurs with $N=Ct^2$ and positive integer $t$, with the specified geometry of that row. In particular, an actual beta row at $t=2$ is a scaled copy of the pair in Theorem A. The table by itself is only a necessary arithmetic list. We do not need a converse to this list.

The classical counts are sums of two squares, allowing a zero summand, and three or six times a square. For existence, a triangular grid of order $k$ inside a triangle is obtained by parallel lines at the integer multiples of $1/k$ in barycentric coordinates. The induced up and down triangular cells cover the triangle with pairwise disjoint interiors and all have the three side lengths scaled by $1/k$. For two positive integer legs $m,n$, the altitude of the right triangle to its hypotenuse $c$ divides it into similar triangles of scales $m/c,n/c$. Subdivision by the grids of orders $m,n$ gives $m^2+n^2$ congruent pieces of scale $1/c$ contained in the two closed regions. For the factors three and six, join the center of an equilateral triangle to the vertices, then optionally bisect each region down its axis of symmetry. Rotation and reflection give congruence, and these sectors have disjoint interiors and exhaust the triangle. Uniform grid refinement multiplies the count by a square.

For the last seven rows $u,v$ are coprime positive integers in both orders. The sign in the norm column means $u^2\pm uv+v^2$ must be an integer square. The local labels follow the displayed factors. The last column gives the residues allowed by testing the two parameters modulo 8, discarding pairs both even, and imposing residues $0,1,4$ for a square norm.

| Row | $C$ | Further test | $C\bmod 8$ |
|---|---|---|---|
| W | $Q$ | | 1,2,6,7 |
| beta | $P$ | | 2,3,7 |
| theta | $b$ | | 0,1,3,5,7 |
| double angle | $b$ | $f<2e$ | 0,1,3,5,7 |
| alpha | $bQ$ | | 0,1,2,5,6 |
| other scalene | $QP$ | | 1,2,5,6 |
| E60 | $uv$ | $-$ | 0,1 |
| E120 | $uv$ | $+$ | 0,7 |
| F1 | $v(u+v)$ | $+$ | 0,1 |
| I120 | $v(u+2v)$ | $+$ | 0,1,2 |
| F2 | $(u+2v)(2u+v)$ | $+$ | 2,7 |
| F3 | $3(u+v)(u+2v)$ | $+$ | 0,3,6 |
| F4 | $(u+v)(2u+v)$ | $+$ | 0,1,2 |

We retain even the provisional scale-one theta and double-angle rows for the arithmetic audit. The following [external geometric inputs](REFERENCES.md#count-reduction) then remove small scales.

* **W at two.** Bonfioli's Corollary 1.9(a) requires $2e\ge f$. If $2e>f$ then $e\ge2$ and $2(f-e)<f$. This is precisely his W-gap theorem at $M=2$. The remaining $2e=f$ forces $(1,2)$ and gives $N=28$. No W-gap implication is applied to beta.
* **Theta.** For tile $(ef,b,f^2)$ and target $(tfb,tfb,teb)$, Bonfioli's theorem theta_te_ge requires $te\ge2f$, impossible at $t=1,2$.
* **Double angle.** For tile $(e^2,b,ef)$ and target $(teb,teb,tfb)$ one has $e<f<2e$. At $t=2$, $(t-1)(f-e)<e$ gives Bonfioli's Theorem F. Its printed theorem starts at two. For $t=1$ we use the separate unit-scale argument following it or Lemma C in Paliy's uniform reduction.
* **Beta at two.** If $3e<f$ and $e=1$ then $f\ge4$ and Corollary 1.7(b) applies. If $e\ge2$ and $4e<f$, use Corollary 1.9(b). Otherwise $f\le4e<f+e$, exactly the band theorem with $M=2$. Hence $3e\ge f$, strictly for $f>3$ by coprimality. Theorem A independently forces $e^2+ef<f^2$.

In particular, for any squarefree $d\equiv3\pmod8$ with $3\nmid d$, a dissection into $4d$ pieces is equivalent to at least one actual beta tiling at two with $P=d$. Indeed a sum of squares equal to $4d$ has both terms even before squaring and would make $d$ a sum of squares, impossible modulo 4. The other classical cases require 3. Only $t=1,2$ can occur, and $t=1$ would require residue 4, missing in every row. At two, residue 3 leaves only beta, theta, double angle and F3. F3 requires 3 and the two equal-coefficient rows fail above. Conversely any actually tiled beta pair has the right area. Necessary conditions on a pair alone do not imply such a tiling.

## 2. The two prime series

**Theorem C.** Let $p>11$ be prime. In the following two series the unrestricted dissection question is equivalent to a single specified beta tiling at scale two.

| Count | Prime class | Unique pair $0<e<f$ |
|---|---|---|
| $4p$ | $p\equiv11\pmod{12}$ | $p=3f^2-e^2$ |
| $12p$ | $p\equiv1\pmod{12}$ | $e=3h,\ p=f^2-3h^2$ |

In either series, **no dissection exists** if $e^2+ef>f^2$ or $3e<f$. For $12p$ with $p>11$ in the other prime classes no dissection exists either. The $4p$ reduction is due to Paliy. The height condition is the additional restriction in that row. No priority claim is made for the $12p$ reduction.

**Arithmetic exhaustion.** First take $4p$ in its indicated class, or $12p$ with any prime $p>11$. A prime $3\bmod4$ occurs to an odd power, namely $p$ or 3 respectively. Neither count is three or six times a square. Only $t=1,2$ are possible by factorization, and residue 4 modulo 8 excludes one. At two the coefficient must be $p$ or $3p$. The first three small-scale tests leave no W, theta or double-angle row.

For $bQ,QP$ both factors exceed one. If the product is $3p$, the smaller must be 3. Since $Q\ge7$, only $b=3$ could do this, but then $Q=7$. In F2 both factors are at least 3, and one equal to 3 forces $u=v=1$. In F4 the smaller $u+v=3$ would give the larger factor 4 or 5. F3 contains 3 and two other factors greater than one. None of these products is $p$ or $3p$.

In E60 and E120 the smaller factor has to be 1 or 3. For 1, $x^2\pm x+1$ lies strictly between consecutive squares for $x>1$. For 3 the other factor is $p$. For $x>5$, $(x+1)^2<x^2+3x+9<(x+2)^2$. For $x>8$, $(x-2)^2<x^2-3x+9<(x-1)^2$. In F1 and I120 the smaller factor $v$ is again 1 or 3. For $v=1$ we have $u>1$. For $v=3$ we have $u=p-3$ or $p-6$, both greater than 5, and the positive-norm inequality applies.

Thus a realization must be beta. For $12p$ this gives $3p=3f^2-e^2$, so $e=3h$ and $p=f^2-3h^2$. The odd prime $p$ is $1\bmod4$ by opposite parity of $f,h$ and $1\bmod3$ since $3\nmid p$. This proves the exclusion of the other classes.

**Existence of the arithmetic pair.** In both indicated prime classes 3 is a square modulo $p$ by quadratic reciprocity. The ring $\mathbb Z[\sqrt3]$ is norm-Euclidean. Rounding both rational coordinates in a division step leaves absolute norm at most $3/4$. The kernel of evaluation at either root modulo $p$ has index $p$, so a generator has norm $\pm p$ by the determinant of multiplication. Since the norm is a square modulo 3 it is $-p$ in the first series and $+p$ in the second.

Choose the first embedding $x$ positive and let $y$ be the absolute value of the conjugate. Then $xy=p$. Write $R_0=\log(2+\sqrt3)$ and $z=\tfrac12\log(x/y)$. Multiplication by $2+\sqrt3$ translates $z$ by $R_0$. Conjugation followed by a possible change of overall sign negates $z$. Thus choose $0\le z\le R_0/2$. The negative-norm generator is $e+f\sqrt3$ and the positive-norm generator is $f+h\sqrt3$. Respectively $e/f$ and $3h/f$ equal $\sqrt3\tanh z$ and hence lie in $[0,1]$. Equality at an endpoint would make $p$ a square or a multiple of 2 or 3. The pairs are primitive by primality and, in the second series, $3\nmid f$.

**Uniqueness and reverse implication.** Two negative-norm pairs $(e,f),(E,F)$ give $p\mid(eF-Ef)(eF+Ef)$ and $0<eF+Ef<2fF<p$. In the positive-norm case the factorization uses $h,H$ instead and $0<hF+Hf<2fF/3<p$, since $p>2f^2/3$ and likewise for $F$. In each case the difference factor must be zero because its absolute value is smaller than $p$. The ratio and then the norm fix the pair. Conversely a tiling of that pair is a dissection of the required size by area. This establishes both directions of the stated equivalence. The surviving interval is only a necessary test.

## 3. Infinitely many exclusions beyond the quartic comparison

Paliy's previous test at two requires
$$
f q(r)>2-r^2,\qquad q(x)=4x^4-11x^2+4,\qquad
\rho=\sqrt{(11-\sqrt{57})/8}.
$$
The function $q$ is decreasing on $(0,1)$, $q(g)=1-g>0$, and $q(\rho)=0$. Thus $g<\rho$. In fact the new test implies this quartic test for every primitive pair. For $f\ge6$ we have $fq(r)>6(1-g)>2$ when $r<g$. For $f=2,3,4,5$ the largest admissible numerators are $1,1,1,3$ respectively. Substitution gives a positive margin in all four cases, as does any smaller numerator since $f q(x)-(2-x^2)$ decreases on $(0,1)$ for $f\ge2$.

**Corollary D (comparison of filters).** In each series of Theorem C let $E(Y)$ count primes $p\le Y$ in its indicated class for which the unique pair passes the beta band and the quartic test but fails Theorem A. Then, assuming the [sector prime theorem](REFERENCES.md#prime-sectors),
$$
E(Y)\sim
\frac{\operatorname{artanh}(\rho/\sqrt3)-\operatorname{artanh}(g/\sqrt3)}
     {2\log(2+\sqrt3)}\frac{Y}{\log Y}.
$$
The constant is strictly positive. This is a comparison of necessary tests. Individual numbers may already have other exclusions.

Here are the details for both signs of the norm. Use the calculation of Paliy, FOUR_PRIME, Section 2, with the second embedding negated for negative norm and unchanged for positive norm. The ring has class number one, two roots of unity and regulator $R_0$. A unit cannot have norm $-1$ by reduction modulo 3, and $2+\sqrt3$ is the least unit greater than one with positive first embedding, by the Pell equation. In either quadrant use the positive coordinates $x,y$ of Section 2. For $0<s<t<1$ impose $xy<Y$ and
$$
\operatorname{artanh}(s/\sqrt3)<z<\operatorname{artanh}(t/\sqrt3).
$$
The change of variables to $xy,z$ has absolute Jacobian one. The area equals $Y$ times the displayed interval length. Intersect the wedge with the positive square of side $4\sqrt Y$, then subtract the intersection with $y>Y/x$. Both sets are convex, and the boundary contributes $O(\sqrt Y)$ lattice points. Applying Mitsui's theorem as formulated by Kai to the invertible classes modulo $(2)$ and summing gives a logarithmically weighted main term of area divided by $2R_0$ with error $o(Y)$. Inert prime elements have absolute norm a prime square, with at most one unit translate per orbit in this angular window, giving at most $O(\sqrt Y\log Y)$ weighted contribution. The ramified primes have bounded contribution. All remaining prime elements in the window correspond bijectively to the folded pairs of Section 2, by the norm sign and uniqueness. In negative norm, $p=3f^2-e^2$ forces $p\equiv11\pmod{12}$ for odd $p>3$ by reduction modulo 3 and 4. The positive-norm case gives $p\equiv1\pmod{12}$. Partial summation removes the logarithmic weight.

Take $s=g$ and $t=\rho$. The beta band is automatic there. Since $\rho$ is a simple root, pairs in the window failing the finite quartic correction lie within $O(1/f)$ of $\rho$. This costs $O(1)$ numerators per $f$ and $O(\sqrt Y)$ pairs in total in either series. This proves the stated asymptotic. It is not needed for the finite list.

## 4. The finite list and its audit

**Proposition E (computer-assisted, conditional on the stated geometry).** Every integer in [the 677-row table](data/without_prior_verdict.csv) and [the separately credited row](data/known.csv) is impossible. These sets are disjoint. The word “without” describes the source search in [REFERENCES.md](REFERENCES.md#scope-of-the-prior-result-search). No assertion about priority is a mathematical premise.

Start with the primitive pairs of $N=4P\le10^6$ which passed the quartic inequality and fail $e^2+ef<f^2$. Since $P>2f^2$, it suffices to take $f\le\lfloor\sqrt{10^6/8}\rfloor$. There are 1109 such pairs and 1109 distinct counts. Each of those pairs also passes the older beta exclusions in the [13 December census](REFERENCES.md#comparison-with-previous-tests). This check is made directly in the scope audit.

For each count, enumerate every $t$ with $t^2\mid N$ and all rows at coefficient $C=N/t^2$. Reject only the small scales of Section 1 and beta at two by the band, the quartic comparison and Theorem A. Keep every other alternative. Give precedence to the classical set. Across the 1109 counts the two independent enumerations agree on all 8893 arithmetic representations. The result is 172 classical counts, 259 counts with another surviving row, and 678 counts with none. For example $19052$ loses $(28,43)$ but retains $(23,42)$, both at beta scale two. No verdict on $19052$ follows.

For the 678, a further audit reclassifies the representations without using their rejection labels or the quartic test. Each $d=N/4$ is squarefree and greater than 6. Thus $t=1,2$ are the only possible scales. The exact records give the following counts.

| Family | Scale one | Scale two | Reason for exclusion |
|---|---:|---:|---|
| theta | 672 | 1054 | $te<2f$ |
| double angle | 631 | 1009 | Unit-scale argument and Theorem F |
| W | 0 | 199 | Below threshold or W-gap |
| beta | 0 | 1076 | 189 by the band and 887 by height |
| All remaining families | 0 | 0 | No representation |
| Total | 1303 | 3338 | 4641 representations |

The 887 height rejections include 209 pairs already rejected by the quartic inequality. Exactly 678 pairs pass that inequality, one for each count. In particular the global decisions of this table use no quartic lemma. The residue-4 argument for scale one in Section 2 does **not** apply to $N\equiv8\pmod{16}$. There are 125 such counts here. This is why the unit-scale rows are explicitly retained and checked.

| Comparison up to $N=10^6$ | Band and quartic | Lost by height | Still pass |
|---|---:|---:|---:|
| $4p$ in Theorem C | 1700 | 212 | 1488 |
| $12p$ in Theorem C | 620 | 71 | 549 |

The two losses are subsets of the 678. The $4p$ column includes Bonfioli's 668. Removing it leaves 211 counts of the first kind, 71 of the second and 395 further counts. The remaining numbers in the last column are candidates under those tests, without any general assertion of existence or open status.

**Two checkable examples.** For $3756=12\cdot313$, $313=19^2-3\cdot4^2$ and the beta pair is $(12,19)$. The quartic margin $4e^4-11e^2f^2+4f^4-f(2f^2-e^2)$ equals $21422$, but $e^2+ef-f^2=11$. The only other rows are theta and double angle at two for $(155,158)$ and $(469,470)$. For $6476=4\cdot1619$, $1619=3\cdot25^2-16^2$ gives $(16,25)$ with corresponding margins $39794$ and $31$. The only alternatives are theta and double angle at two for $(809,810)$. The prime checks require trial division only through 17 and 40 respectively.

## 5. Why the enumerations cover the table

The first enumerator, [casos.py](certificates/casos.py), loops over square divisors. For $Q,P$ solve $e^2=kf^2-C$ with $k=2,3$ and $f^2\le C/(k-1)$. For the difference rows factor $C=(f-e)(f+e)$ and recover the parameters by half-sum and half-difference. For $bQ$ and $QP$, take ordered factors $x,y$ in the written order. In both cases $f^2=y-x$ and respectively $e^2=y-2x$ or $e^2=2y-3x$. For the seven norm rows, the listed factors are linear in $u,v$. Enumerate both orders, dividing out the extra 3 in F3 and checking integrality of the inverse in F2. Check positivity, primitivity and the square norm exactly. The classical set is tested directly by squares.

The second enumerator, [directo.py](certificates/directo.py), factors each count to obtain all possible scales, uses the sum-of-two-squares theorem, directly scans primitive parameters for $Q,P,bQ,QP$ up to $f=1000$, and inverts the difference of squares for theta and double angle. Its norm rows use an independent parametrization. For $A>B>0$ primitive with $C_0^2=A^2+AB+B^2$, reduce $(A+C_0)/B=u/v$. Substitution gives
$$
A=(u^2-v^2)/k,\qquad B=v(2u+v)/k,\qquad k=\gcd(u-v,3).
$$
Indeed $u^2-v^2$ is coprime to $v$, $u+v$ is coprime to $2u+v$, and $\gcd(u-v,2u+v)=\gcd(u-v,3)$ for primitive $u,v$. Thus $k$ is exactly the common divisor. The inequality $A>B$ gives $u>2v$, whence $A>u^2/4$ and $B>2u/3$. Every tested coefficient is at least $AB>u^3/6$, so the range through $u=182$ suffices. The negative norm with unequal parameters $A>B$ reduces to the positive norm at $(A-B,B)$, whose product is smaller. Equality in the original negative norm leaves the primitive pair $(1,1)$. Both orders are tested. Equality of the two transformed positive parameters cannot give a nonzero square norm.

The independent prime scans also go from primes to pairs. For $4p$ scan $p/3<f^2<p/2$. For $12p$ scan $6h^2<p$ and test $p+3h^2=f^2$. The latter program also checks the 13 residue sets directly. All arithmetic uses integers. The five original programs and their traces are preserved. The [scope audit](audit.py) reads the traces and checks all classifications and cross-references described above.
