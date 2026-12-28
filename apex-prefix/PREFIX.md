# A prefix of length f at a three-angle apex

**Ivaj · Research note for review · 28 December 2026**

This note supplies the geometric step left open in the preceding direction note. It reconstructs Denis Paliy's local method in the range needed here. The proof uses his ideas of shortening rows, testing the first common endpoint, reversing a run and transposing a reflected row. The two main simplifications are to stop after $f$ steps **in total** and to use the same bound on the sum of all relevant widths and shifts in both height ranges. The proof below does not take a height, axis, corner-grid or walk theorem as input. The source map at the end records the mathematical debt to Paliy and the earlier work of Vico Bonfioli.

## 1. Statement and conventions

Let $0<e<f$ be coprime integers and put
$$
 a=ef,\quad b=f^2-e^2,\quad c=f^2,\quad r=e/f,\quad
 g=(\sqrt5-1)/2,\quad F=f-1 .
$$
Assume $r>g$. Thus $b<a<c$ and $2e>f$. Let $\alpha,\beta,\gamma$ be opposite $a,b,c$. With $2\cos\delta=r$, the sine rule gives $\alpha=\pi-2\delta$, $\beta=3\delta-\pi$, $\gamma=\pi-\delta$. In particular
$$
 \pi=3\alpha+2\beta,\qquad \gamma=2\alpha+\beta,\qquad
 0<\beta<\alpha,\qquad 2\gamma>\pi .
$$
The ratio $\alpha/\beta$ is irrational. Otherwise $e^{i\delta}$ would be a root of unity and its sum with its inverse, the rational number $r$, an algebraic integer. Equivalently use the monic recurrence $S_{j+1}=XS_j-S_{j-1}$ with $S_0=2,S_1=X$ to see that $S_j(r)=2$ for some $j>0$ would force $r$ integral.

**Prefix theorem.** Suppose the closed triangle with legs $2fc$ and base $2e(3f^2-e^2)$ is the exact union of finitely many closed triangles of sides $a,b,c$ with disjoint interiors. Both hands and arbitrary T-junctions are allowed. Then there is a walk from the apex of $f$ whole $c$ sides, each parallel and codirected with one of the two inner rays of the apex fan.

The base angles are $\beta$ by $\cos\beta=r(3-r^2)/2$. The apex angle is $3\alpha$. By coefficient comparison, the apex consists of three $\alpha$ corners and each foot of one $\beta$. Measure depth from the apex in units of $c\sin\delta$. Both inner unit rays $R,S$ have vertical component $-\sin\delta$ with the base horizontal below. The base depth is $2b/f$, nonintegral since $f>2$ and $\gcd(f,b)=1$. Every positive endpoint actually reached by the proposed steps is interior. Its vector is in the strictly interior cone spanned by $R,S$, and its depth is integral. We never assume a prospective step fits.

### Local geometry

A **wall** is a straight segment of tile edges, including a boundary segment. Its two sides are its banks. Along an internal line every segment of whole edges on one bank has a cover by collinear edges on the other. This follows by filling the opposite half-disk at generic points and taking closures. A **straddle** means an edge passes through the point in its relative interior, contributing a straight sector. An endpoint is **clamped** for a cover if no edge of the covering bank straddles it along the line. Two clamps give a cover by whole sides. At internal junctions of a wall a transverse straddle is impossible. At a point on an exterior side one may count the outside half-plane as a straight sector for angle tests. No target corner contains a $\gamma$, two $\beta$ angles, or a through segment. In particular, a point with a corner and an actual straddle is interior. If a line continues on both sides of a point with tiles on both banks, the point is interior by convexity. If the line is exterior, a slant transverse to it at an internal junction still enters the interior and has an opposite bank. Whenever we take a cover on an internal wall, it is enough to know that a single relative interior point is inside the target. Convexity places the whole relative interior there. If a transverse endpoint of the elementary boundary case reaches a target corner carrying the up cell's $\gamma$, there is already a contradiction. These facts specify the boundary conventions below.

All filled angle gaps are tested by comparing the coefficients of $\alpha,\beta$, with a straight sector counted as $(3,2)$. For example, a gap of $j\alpha$ has exactly $j$ corners of angle $\alpha$. A gap of $\alpha+2\beta$ contains no $\gamma$, and $\alpha-\beta$ cannot be filled. When two rays bound the available sector we always count the sector on the specified bank. In particular an edge on the other bank may have a different length.

Read consecutive whole sides on one bank in a chosen direction. Use letters

| Letter | $A_1$ | $B_1$ | $C_1$ |
|:---|:---:|:---:|:---:|
| Side | $a$ | $b$ | $c$ |
| First and last angle | $\beta,\gamma$ | $\alpha,\gamma$ | $\alpha,\beta$ |

Subscript 2 reverses the pair. A name such as $B_2^s$ denotes $s$ consecutive letters. For two unit vectors $A,B$ at angle $\alpha$ in either order, use $p=cA$, $q=bB$. An **up cell** at $P$ is the tile with vertices $P,X=P+p,Y=P+q$ in angle order $\alpha,\beta,\gamma$. Its **slant** is $XY$ of length $a$. A run along $A$ toward $B$ is a string of $C_1$ on that bank. The **standard down cell** has vertices $X,Y,P+p+q$ with angles $\gamma,\beta,\alpha$. A match on the slant uses exactly the segment $XY$ on the opposite bank. Its angle at $X$ is either $\gamma$ (standard) or $\beta$ (reflected). These are the only two positions by congruence. An adjacent tile sharing the whole initial $b$ with $\alpha$ at the same start will be called a **mirror**. This is different from reflection in the slant.

A match at a junction on the baseline leaves $\alpha$ or $3\alpha$ up to the forward ray. Thus the next letter starts with $\alpha$. After a reflected slant, if the next letter is $C_1$, the other two $\alpha$ sectors give an $\alpha$ neighbor across its initial $b$. All these assertions follow inside the half-plane of the run.

### Whole covers

For $0<j<f$, a cover of $jb$ is pure $b$ by reduction modulo $f$. A cover of $ja$ is pure $a$. Indeed, writing $ja=xa+hf b+zc$ gives $j=x+tf-he$ and $te=hf+z$ for integers $h,t$ with $h\ge0$. If $h>0$, then $t>h$ and $j\ge f$. If $h=0$, then $t=0$ is forced. In a cover $kc=xa+hf b+zc$, $k<f$, one has $x=he+tf$ and $k=z+hf+te$. If $h>0$ then $h+t\ge1$ from $x\ge0$ and $e<f$, giving $k\ge f$. Therefore, for $0\le k,l<f$, every whole cover of $kc+lb$ has counts in the order $(a,b,c)$
$$
 (0,l,k)\quad\text{or}\quad(f,l,k-e). \tag{1}
$$
Indeed remove $l$ copies of $b$ by reduction modulo $f$ and apply the $kc$ calculation with $h=0$, using $2e>f$. The second choice requires $k\ge e$.

## 2. Three local rules for a row

Use coordinates $(i,j)=P+ip+jq$. The end of a run of $k$ cells is $Z_0=(k,0)$ and put $Z_j=(k-j,j)$. In testing a terminal slant we require that its opposite bank exists and is clamped at the terminal point. Throughout, "matches whenever clamped" includes this existence requirement. For an exterior slant we will explicitly use the outside sector instead when applicable. This is automatic at an internal junction of the baseline. A non-$a$ start opposite the slant forces the following **diagonal obstruction**. Whenever the consecutive near-bank slants $Z_0Z_1,\ldots,Z_{j-1}Z_j$ have been supplied, the other bank straddles $Z_j$, for $1\le j\le k<f$. Otherwise a whole cover of $ja$ would start with a non-$a$. We prove impossibility of this obstruction, allowing it to be inherited from an earlier part of the diagonal. A terminal suffix inherits it through its own width. A new row ending at $Z_1$ inherits it through at most $k-1$ steps once $Z_0Z_1$ is present. In using a prescription of straddles at supplied endpoints, a prefix means any actual chain from the initial point, with no breaks, on the specified bank. In particular, shifting the initial point is justified only after adjoining the sides already forced to the newly tested chain. The opposite sides of an obstructed diagonal stay on the same line. A supplied continuation cannot turn toward the exterior along an interior line of the convex target. If an endpoint were itself on the exterior and no opposite edge passed over it, the prescribed straddle would already fail.

**Rule S (short run).** Give the first up cell allowances $(h,n)$, $1\le h\le F$, $0\le n\le F$, with these properties.

1. At $Y=P+q$ there is no straddle on the slant line. In case of a horizontal straddle parallel to $A$, the lower bank from $Y$ toward $-A$ has a chain of $l\le n$ whole $b$ edges ending at a clamp on the upper bank.
2. If $h>1$ and the standard down cell and the next up cell at $Y$ are present, that start has $(h-1,n)$.

Here and below the lower bank is the side toward $-B$. This recursive condition is finite. It can be weakened by decreasing $h$ or increasing $n$. A run of $k\le\min(e,h)$ starting thus cannot have the diagonal obstruction, so its clamped last slant matches.

First note three elementary starts with $(F,0)$. The transverse side along $B$ may be exterior, the other bank may start with a non-$b$, or there may be a mirror. In the second case all supplied initial chains of $j<f$ transverse $b$ edges end at a straddle along $B$ by purity. In the exterior case every supplied continuation stays on that boundary line. These facts exclude both tested transverse straddles. For a mirror the two angles $\gamma$ at $Y$ exclude any straight sector. If a shift as in condition 2 occurs, the down and new up add $\beta,\alpha$, leaving $\alpha+\beta$. The neighbor across the new $b$ thus shows $\alpha$ or $\beta$, giving a mirror or non-$b$ start. Induction on the required depth proves the assertion. In particular a neighbor of angle $\alpha$ or $\beta$ across the initial $b$ at its start always suffices.

Prove Rule S by induction on $k$. At $k=1$ condition 1 suffices. Earlier slants at internal junctions match by induction. A reflection there gives an elementary start to the remaining suffix, which inherits the obstruction, impossible by the shorter assertion. Hence all earlier matches are standard. Their tops give a wall from $Y$ to $Z_1$ of width $(k-1)c$. The diagonal straddle at $Z_1$ clamps it there. At $Y$ extend left to the first clamp by $l\le n$ whole $b$ edges as in condition 1, using zero if already clamped. The upper cover consists only of $b,c$ by (1). At $Z_1$ the old $\gamma$ and the preceding down cell's $\alpha$ beside a straight sector leave $\beta$. Thus its last letter is $C_1$.

Take the maximal terminal run of $C_1$. If internal, it follows $C_2,B_1$ or $B_2$, leaving $\alpha+2\beta$ or $\beta$ at its initial $b$, hence an elementary start. If it is the whole cover, $l=0$ and the shift gives $(h-1,n)$. Its width is at most $k-1$ and it inherits the obstruction. This contradiction proves Rule S.

**Rule D (standard down cells).** Assume every supplied initial chain of $j\le k<f$ transverse $b$ edges on the run side has its endpoint straddled along $B$. Then no diagonal obstruction is possible, including an inherited one. Moreover, whenever the terminal slant has an opposite bank and is clamped at its start, it forces the standard down cell. Both conclusions hold with a transverse exterior wall continuing through the supplied tests. In the boundary version use the outside straight sector in place of the prescribed transverse straddle.

Induct on $k$ for both conclusions jointly. Earlier matches are standard by the second assertion at smaller widths. Test first a diagonal obstruction, whether inherited or arising from a non-$a$ opponent. For a reflected match there are two $\gamma$ angles at $Z_1$. Either blocks horizontal overrun at $Z_1$ and is impossible directly at $k=1$. Otherwise the tops of the earlier down cells give a wall of $(k-1)c$ clamped at both ends. Its cover contains no $b$ by (1). At $Y$ the transverse straight sector, old $\gamma$ and down cell's $\beta$ leave $\alpha$. Thus the first letter is $C_1$ and so is every subsequent letter. Indeed the shorter prefixes have the same transverse hypothesis after adjoining the first transverse step. Their standard down cells force $\alpha$ at the next start. This argument works even if (1) offered an exchange for $a$ sides.

A diagonal obstruction now passes to a shorter run with the same hypothesis. In the reflection case the shorter run's last slant at $Z_1$ is clamped by the two $\gamma$ angles, hence forces another standard match. But the two $\gamma$ angles, the earlier down cell's $\alpha$ and the upper terminal $\beta$ leave only $\alpha+\beta$, too small for $\gamma$. This proves Rule D. In using this rule the relevant terminal point has an opposite bank on its slant. In particular at a junction with a transverse straight wall the slant enters the interior. The argument for a diagonal obstruction by itself only needs the prescribed diagonal straddles.

**Rule P (paired banks).** Suppose a $c$ line starts with two reflected up cells and each run has the matching property at clamped slants through the indices tested. While both are supplied, neither terminal slant can be straddled. A straight sector together with the two $\beta$ angles leaves $3\alpha$. At least one of the distinct slant lines is then clamped, and its match requires $\beta$ or $\gamma$, impossible. The same count excludes an exterior half-plane there. Both matches are present. What remains consists of $2,4$ or $6$ angles $\alpha$, split by the forward ray into one or three on each bank. The line continues, with an $\alpha$ start on each bank. When one bank starts $b$ instead of $c$, each later supplied endpoint of fewer than $f$ consecutive $c$ steps on the other bank is straddled on that line, by (1) from the divergence. On the continuing bank the slant matches, leaving one or three $\alpha$ angles. This proves the rule, including a line already opposed by a $b$ start.

## 3. Strips and turns with short widths

**A strip.** Let a run along $A$ facing $B$ of width $m<e$ start with $(h,n)$ and end at $D$ with a standard last down cell. On the line from $D$ in direction $B$ on the side toward $-A$, suppose the first $s$ letters are $B_2$, counting this down cell first. Write $D_i=D+ibB$, and require $m+s\le h$. The $i$-th such tile has a horizontal $c$ edge ending at $D_i$. If the upper bank there toward $-A$ exists and is clamped, its whole cover, read toward $+A$ after the least left extension to a clamp, starts with $c$ and has $w$ copies of $c$ and $l$ copies of $b$, $1\le w\le m$, $0\le l\le n$. If it ends in $\beta$ the terminal $C_1$ run matches at its last slant whenever clamped.

Indeed take the last nonempty suffix with all down cells standard. It has the given start or a fresh elementary one after a reflection by Rule S. Its tops supply $wc$ ending at $D_1$. The least extension $lb$ exists by condition 1. A first $b$ on the cover would give a nearer clamp if $l>0$, and is excluded by (1) if $l=0$. A final $\beta$ gives $C_1$ and its terminal run starts as in Rule S, with at least $h-1$ depth. If another $B_2$ follows, the two $B_2$ letters leave just $\beta$, hence that final cell is present and the next $B_2$ is its standard match. This repeats up to level $s$, with depth at least $h-i$ on the new row at level $i$. Every reset uses an elementary start. If a shift adds one to a starting cost and a reset has cost zero, the final run has cost at most the original cost plus $i$. We will use this explicit bookkeeping later.

**A bridge.** Name the *new* directions $A,B$. On the line from $D$ to $P=D+kcB$ suppose the bank toward $+A$ has $k$ consecutive whole $c$ sides and then the $b$ side of the new up cell at $P$. On the opposite bank the first letter at $D$ is either $B_1$ or $B_2$. In the $B_2$ case it is the standard last down cell of a supporting run along $A$ facing $B$ ending at $D$, of width $m$ and start $(h,n)$. In the $B_1$ case take $m=n=0$ and omit strip hypotheses.

**Turn rule.** Suppose $k<e$, $m<e$, $k\ge1$, $1\le h'\le F$, $n+k\le F$, and in the supported case $m+h'\le h$. Then the new start has $(h',n+k)$.

Follow the transverse tests for $j=1,\ldots,h'$ as long as shifts actually supply them. A transverse straddle gives both exclusions at that step. At the first common endpoint $E=P+jbB$ the opposite word from $D$ has $k$ letters $C$ and $j$ letters $B$ by (1). No earlier $c$ endpoint through $P$ aligned since this word began with $b$. Its final letter cannot be $B$, since removing it gives an earlier alignment. Each maximal $C_1$ run starts after a letter ending with $\gamma$ or $\alpha$. The gap $\beta$ or $\alpha+2\beta$ gives an elementary start, hence Rule S applies. At an internal end the next start must be $\alpha$, so the next letter is $B_1$.

**Reverse strip test.** A maximal $C_2$ run ending at $G$ cannot have every supplied transverse $b$ chain from $G$ toward $-A$ on its bank straddled at every step through $n+k$. In particular a $\beta$ neighbor across this transverse $b$ at $G$ is impossible, by purity.

Take the earliest such run, of width $d\le k$ starting at $V$. Reverse it along $-B$ toward $-A$. Rule D gives all standard down cells, since the slant at $V$ is clamped by the continuing line. The terminal $\beta$ and standard $\gamma$ leave $\alpha$ there, forcing a preceding $B_2$. This must be in an initial $B_2$ block. Indeed a $B_2$ cannot follow a $B_1$ (two $\gamma$), a $C_1$ (matched), or a $C_2$ (the gap $\beta$ gives the prohibited earlier test). Thus $V=D_s$, $1\le s\le j$. If the word began with $B_1$ this is already impossible.

The reversed down cells give an edge from $Y=V-bA$ to $V$ of type $B_1$ toward $+A$ on the upper bank, and a parallel chain of $d$ whole $c$ sides from $Y$ to $Z=G-bA$. By the strip assertion, the horizontal cover ending at $V$ starts with a non-$b$ and contains at most $n$ letters $B$. The last horizontal $b$ therefore has a predecessor. This clamps the far bank of $YZ$ at $Y$, since that predecessor projects into the half-plane a vertical straddle would occupy. At $Z$ the prescribed transverse straddle clamps it too. The cover of $dc$ has no $b$. At $Z$ the angle from $-B$ to $-A$ is $\alpha$, so it ends with $C_2$.

Reverse just the final $C_2$ run. Its transverse chain already has the step $GZ$ before it. Since $n\ge1$ if that horizontal $b$ exists, Rule D applies again, using at most $1+d\le n+k$ steps. An internal start of the suffix would require the preceding letter to end in $\alpha$ by the standard match there. None of $A_1,A_2,C_1$ can do this. Thus the entire parallel cover is $C_2^d$. At $Y$ the horizontal wall prevents a slant overrun, forcing another $B_1$ on that same horizontal cover and a further parallel chain. Repeat. After $i$ such horizontal sides there is still a predecessor, $i\le n$ and $i+d\le n+k$. This forces more than $n$ copies of $b$, impossible. Notice that the argument allowed $a$ on a parallel cover and used only the non-$b$ start and $b$ count of the supporting strip.

**Terminal tests at the alignment.** Use angular coordinates $A=0,B=\alpha$. The new up cell at $E$ occupies $[\pi+\alpha,2\pi-\beta]$. A final $C_1$ on the opposite word occupies $[\pi+\alpha-\beta,\pi+\alpha]$. A horizontal straddle would leave $\alpha-\beta$. A straddle on the new slant would leave $\alpha$ beside the $C_1$ slant, giving a non-$a$ opponent at a clamped slant, impossible. A final $C_2$ occupies $[\pi,\pi+\alpha]$. A new slant straddle would leave a forbidden $\beta$ neighbor across its transverse $b$. A horizontal overrun must admit the required extension by the reverse strip test. An assertion that every supplied prefix has a straddle quantifies only over the prefixes of whole $b$ edges that actually occur on that bank. Its negation gives an **existing** prefix ending without a straddle, whether or not any longer prefix continues. The reverse strip test rules out the universal assertion. Hence there is a prefix of at most $n+k$ whole $b$ sides ending at a clamp, as required.

If a down cell and the next up cell at $E$ are supplied, the sector $[\alpha,\pi+\alpha]$ is the opposite bank. A terminal $C_1$ there matches and leaves only $\alpha$ sectors up to $+B$. A terminal $C_2$ cannot have a $\gamma$ at the next $b$ start, since this would leave the prohibited $\beta$ neighbor. Thus the new start is elementary for all remaining tests. This proves the turn rule.

## 4. The early part of the argument

We next prove a stronger restriction at small total width. This is needed because $ec$ may be replaced by $fa$ in a later cover. The point of the restriction is to control the first letter of that cover. We track actual configurations, so a reference to a preceding run always includes its down cell or its other stated support.

### Histories

Use the following descriptions of a start, with cost $u$.

* The three elementary starts of §2 have cost zero.
* A bridge beginning opposite $B_1$ has cost $k$. A bridge beginning opposite $B_2$ has cost $u_0+m_0+k$ when the supporting run has cost $u_0$ and width $m_0$. For now all bridge widths and supporting widths are less than $e$.
* A shift from an up cell through its standard down cell to an up cell at its transverse endpoint adds one. An elementary start allows a reset to zero. At the first alignment of a bridge followed by a shift, use the elementary description proved in §3. At a shift of a mirror use the elementary description of §2.

Call these histories ordinary. For any $u<F$ they give allowances $(F-u,u)$. This is induction on the description. For a supported bridge use $h=F-u_0$, $n=u_0$, $h'=F-u_0-m_0-k$, so $m_0+h'\le h$ and $n+k\le F$. The analogous calculation without a support takes $h'=F-k$, $n=0$. Shifts decrease depth by one. Resets can only improve the bounds. When an upper bound rather than the minimum cost is recorded, smaller depth and larger extension are harmless.

For this section alone also allow the following zero-cost descriptions, with total budget $e$ instead of $F$. Prescribe straddles on the transverse line for every supplied prefix of $b$ sides through depth $e$, or through depth $l-1$ followed by one of two conditions at $l\le e$ whenever the tested up cell is supplied there.

1. There is a second $\gamma$ on the opposite side of the transverse line. Its sector begins at angular distance $0,\alpha$ or $\beta$ from $-B$ toward $+B$ in that half-plane. The remaining angle adjacent to $+B$ is $\alpha+\beta,\beta$ or $\alpha$. Thus a shift through that point has an elementary start, and the two $\gamma$ angles preclude straddles.
2. There is a straddle on the line at angle $\alpha-\beta$ from $A$ toward $B$, or the outside straight sector on that line along an exterior side. This is neither a horizontal nor a slant straddle. It prevents a standard down cell there. In coordinates $A=0,B=\alpha$ the upper gap from the horizontal to this straight sector would be $\alpha-\beta$, impossible.

Thus these additional starts have $(e,0)$ and their histories have $(e-u,u)$ when a positive depth remains. Indeed the turn calculation in this case takes $h=e-u_0$, $n=u_0$ and $h'=e-u_0-m_0-k$. With no support use $h'=e-k$. Every positive depth in this smaller budget still satisfies the short hypotheses. These additional starts enter only the early conflict argument and applications of its conclusion. If a target corner were reached in either exceptional test, the up cell there would already supply a forbidden $\gamma$. For a terminal test with no subsequent shift the same angle arguments apply. Subsequent sections use ordinary histories except when invoking the result below.

### Early conflict lemma

Let a supporting run along $A$ facing $B$ of cost $u$ and width $m$ end at $D$ with its standard down cell. Suppose there are $s\ge1$ letters $B_2$ from $D$ along $B$ on the side toward $-A$, the first supplied by that down cell. Write $G=D+sbB$. Read from $G$ toward $-A$ on the side toward $+B$. If
$$
 u+m+s+v\le e ,
$$
none of the following can be the first tile on this bank.

* $B_1$, with $v=0$.
* $C_1$ with an $\alpha$ or $\beta$ neighbor across its initial $b$ at $G$, with $v=0$.
* $B_2$ supplied by the standard last down cell of a run along $-B$ facing $-A$ ending at $G$, with $v=t+d$ for width $d$ and **any** start having the Rule S allowances $(e-t,t)$, $0\le t<e$.

Only the first supporting run, of cost $u$ and width $m$, must carry a history as above. The opposing run in the third conflict is allowed the stated numerical allowances alone. In particular we need not trace its past. We prove all three assertions together by induction on $u+m$. The following transfer describes exactly the use of the induction hypothesis.

At a first alignment of a bridge in §3 write $u_0,m_0$ for the support cost and width, both zero if absent, and $k,j$ for the bridge width and first alignment level. Suppose its opposite word ends in $C_2^d$. Immediately preceding this run there is $B_1$ or the end of an initial block $B_2^{s_0}$, $s_0\le j$, by §3. Indeed $C_1$ forces a following $\alpha$, and $B_2$ can follow neither $B_1$ nor $C_2$ nor $C_1$. Suppose the reversed $C_2^d$ has allowances $(e-v',v')$ for which $v'+d\le e$. Its clamped terminal slant matches by Rule S. A preceding $B_1$ is impossible, since its $\gamma$ with the reversed terminal $\beta$ leaves only $\alpha$. At an initial block a standard match gives the third conflict for that earlier support with charge $v'+d$. A reflection leaves $2\alpha$ between the preceding $\alpha$ and the two $\beta$ angles. The first $\alpha$ beside the horizontal ray gives a $B_1$ or a $C_1$ with an $\alpha$ neighbor. These are the first two conflicts. Thus this transfer is impossible whenever
$$
 u_0+m_0<u+m,\qquad u_0+m_0+s_0+v'+d\le e. \tag{2}
$$
In particular it excludes any zero-cost description, ordinary or additional, at such a reverse start if $u_0+m_0+k+j\le e$. With no supporting run the preceding $B_1$ contradiction already suffices.

Apply the strip procedure of §3 to level $s$ in the proposed conflict. Here $m<e$, and the proposed first tile at $G$ clamps the upper cover there. The unextended wall runs from $E$ to $G$ with width $w\le m$ in $c$ steps. The row below starts with cost at most $u+s-1$, since a whole shift adds one and any internal suffix resets. At $E$ the lower bank supplies $\gamma,\beta$. Follow the description of its transverse start. The possibilities are a boundary or transverse straddle, a second $\gamma$, or a first alignment of an earlier bridge. The tilted straddle was excluded above by the down cell. If there is an earlier bridge, then
$$
 u_0+m_0+k+j\le u+s,\qquad u_0+m_0\le u-1 . \tag{3}
$$
The first inequality counts the shifts to this endpoint. The second follows because the bridge itself was already in the original history and used at least one step. No new bridge is created by taking a suffix or making a shift. A shift past an earlier alignment was reset.

**If the left end is clamped**, the cover is pure $c$ by (1). Only the proposed $C_1$ can occur. Starting from $G$ its elementary start forces this entire reversed cover to be $C_1$ by Rule S, since at each internal junction a match forces the next $\alpha$. Its terminal $\beta$ at $E$, together with the lower $\gamma,\beta$, precludes any straight sector or boundary, leaving $\alpha-\beta$ in a half-plane. Its slant therefore matches.

A second $\gamma$ from the history is distinct from that match. In coordinates $A=0,B=\alpha$ the second $\gamma$ is entirely in $[\alpha,\pi+\alpha]$, whereas a reversed matching $\gamma$ would occupy $[\beta,\pi-\alpha]$ with $\beta<\alpha$. Two $\gamma$ and two $\beta$ angles leave only $2\alpha$, impossible for a match. A first alignment ending with $C_1$ would add a third $\beta$ and leave $4\alpha$, again impossible for the match. The terminal $\beta$ of the vertical word lies against $-B$, separate from the horizontal match. At an alignment ending with $C_2$ its $\alpha$ leaves $3\alpha+\beta$ before the horizontal match. Removing that match leaves $\alpha$ or $3\alpha$ beside the vertical $C_2$'s transverse $b$. This gives that reversed run an elementary start, excluded by (2)–(3).

**If the upper bank overruns $E$ horizontally**, the first alignment must end with $C_2^d$ by the terminal tests of §3. Reverse this run along $-B$ facing $-A$. Its first transverse $b$ points from $E$ toward $-A$. The segment $GE$ supplies a bridge along $-A$ of width $w$ in the $B_1$ and $B_2$ conflicts. It gives allowances $(e-v',v')$ with $v'=w+v$. For $B_1$ this is the unsupported turn. For $B_2$ write $v=t+d_*$ for its supporting run. Apply §3 with $h=e-t$, $n=t$ and $h'=e-v-w$. This is positive since $u+m+s+v\le e$, $s\ge1$ and $w\le m$. We have $d_*+h'\le e-t$ and $t+w\le v+w<e$. Increasing the resulting extension allowance from $t+w$ to $v+w$ is harmless. This is the only use of the opposing run as a support. For the proposed $C_1$, follow the top cover from $G$. A first $B_1$ must occur before $E$, since the starting $C_1$ run has the short rule and, if it lasted for $w$ full steps, it would align at $E$. The cover contains no $a$, so a change after that run must be $B_1$. This gives the same allowances with $v'\le w$ by the unsupported turn. All these bridge and support widths are less than $e$ by the total bound. The transfer applies, since
$$
 u_0+m_0+s_0+v'+d\le u_0+m_0+j+k+w+v
 \le u+s+m+v\le e .
$$
In particular $v'+d\le e$ and the supporting cost in (2) has strictly decreased. This finishes the induction.

**Consequence.** At any first alignment with $u_0+m_0+k+j\le e$ the reverse of a terminal $C_2$ run has no zero-cost description, including the two additional tests above. More generally, put $T=u_0+m_0+k+j$. If the terminal run has width $d$, its reversal cannot have allowances $(e-t,t)$ for any $t\ge0$ with $T+t\le e$. Indeed $d\le k$ and $s_0\le j$ give $t+d\le e$ and $u_0+m_0+s_0+t+d\le e$. The same transfer now uses the proved lemma, with the third conflict in its allowance form. In particular its first transverse $b$ cannot have an $\alpha$ or $\beta$ neighbor at the start. If that $b$ is under a horizontal overrun, the first clamp reached by a chain of $b$ sides occurs within $u_0+k$ steps by §3. At the preceding steps there are prescribed straddles. Thus at that first clamp one may test the additional conditions with $l\le u_0+k\le e$.

## 5. Mirrors and the transposed row

A mirror can allow an ambiguous first angle on a long upper cover. Only a small initial part of the mirror column needs extra control, since a width greater than $e$ leaves at most $F-e<e$ steps outside that width.

### The elementary transposed test

Interchange the roles of horizontal and transverse lengths. A row now has steps $bC,cD$ with directions separated by $\alpha$, and angles $\alpha,\gamma,\beta$ in that order. For the last slant of a row of $i<f$ cells the same diagonal obstruction is defined, with those two steps in place of $p,q$. There is no such obstruction under either of these conditions.

1. At every endpoint of a supplied initial column of $cD$ sides of up cells, through step $i$, there is a continuing wall on this line or a boundary along it.
2. The opposite bank of that column starts with $b$, or with a reflected $c$ cell whose own run has the clamped-slant matching property through step $i$.

Here the second condition needs the matching property on the opposite bank only. For the first condition the continuations need only hold at the steps actually supplied in the proof. An exterior line suffices whenever tested, since a corner with the additional required sectors cannot occur.

To verify the second condition, follow the supplied column. A $b$ start gives all required straddles by (1). Otherwise at internal junctions of the supplied column the far run matches while it continues, forcing an $\alpha$ start next on that bank. It therefore continues with $c$ or changes to $b$, after which (1) applies. At the last endpoint with both $c$ sides present there are two $\beta$ angles. A through edge in the direction of the near slant would leave $3\alpha$ and force a non-$a$ opposite the clamped far slant, impossible. The two slant lines are distinct. If a near down cell is present there, it adds $\gamma$. No straight sector now fits, since it would leave $\alpha-\beta$. With the far match all remaining angles are $\alpha$, and exactly one is left on the near side up to the forward ray. Thus we have both facts the wall supplies, namely exclusion of the obstructing diagonal straddle and, with a down cell, a clamp and initial $\alpha$ on the new row.

For the transposed test itself induct on the row width, allowing earlier transverse shifts plus the width up to $i$. At width one the endpoint just discussed contradicts the obstruction. Earlier internal slants in a longer row must match by shorter prefixes, and they are standard since two $\gamma$ angles cannot fit in a half-plane. Their tops give a $(w-1)b$ segment for current width $w$, clamped on the left as above and on the right by the obstruction. Its cover is pure $b$. The first angle is $\alpha$ by the left test, and matching on shorter prefixes forces the same starting angle across the row. Each prefix is tested with the already supplied steps of the column. The resulting shorter row inherits the obstruction. This proves the elementary test.

### The special transposed test after a reflected last slant

Take the directions at angles
$$
 A=0,\quad B=\alpha,\quad C=2\alpha,\quad D=3\alpha,\quad W=\pi-\beta
$$
as unit vectors, reflecting coordinates if necessary. Then
$$
 aW=bB-cA=cD-bC .
$$
The first equality follows by the triangle angles and the second by reflection, or by $2\cos\alpha=1+b/c$.

Let a run $H$ along $A$ facing $B$, width $m$, **ordinary** cost $u$, end at $Y$ with a reflected slant match. Write $Y_j=Y+jbC$, $Z_j=Y_j+aW$. That last match has vertices $Y,Z_0,Z_1$. Suppose the $i$ cells
$$
 (Y_j,Y_{j+1},Z_{j+1}=Y_j+cD),\quad 0\le j<i,
 \qquad u+m+i\le e
$$
occur on a straight segment of direction $C$ with the opposite bank filled, with $i\ge1$. We claim that an obstruction from $Y_i$ along $W$ through $m+i$ steps is impossible. The meaning is conditional on the consecutive near-bank slants being supplied as in §2. In particular a clamped non-$a$ start there is impossible. The longer horizon accounts for a succession of shifts to parallel columns.

Induct on $m$, and for fixed $m$ on $i$. The assertion for smaller $i$ forces matches at the internal junctions of this transposed row, and each is standard by the two-$\gamma$ test. Together with the reflected match of $H$ we get the tiles $(Y_j,Z_j,Z_{j+1})$ for $0\le j<i$. Hence $Z_0Z_i$ has $i$ whole $b$ edges. The two $\gamma$ angles at $Z_0$ and the obstructing diagonal straddle at $Z_i$ clamp its other bank. Its cover is pure $b$, read toward $+C$ facing $D$. It has the form $B_2^qB_1^{i-q}$ since $B_1 B_2$ would put two $\gamma$ angles together.

Every internal junction of $H$ has a match by Rule S. If a match is reflected, truncate $H$ just after the last such reflection. The shorter suffix has an elementary start, the same last slant and a weaker required horizon. This reduces $m$. Hence all earlier matches of $H$ may be taken standard.

**Case $m\ge2$.** The preceding down cell gives $\alpha$ beside the two $\gamma$ angles at $Z_0$. The new column cannot begin with $\gamma$, which would leave $\beta-\alpha<0$. Thus $q=0$. Its first $B_1$ has a $cD$ edge at $Z_0$. The gap from $D$ to $-A$ is $2\beta$. The tops of the preceding down cells of $H$ give a horizontal wall of width $(m-1)c$ ending there. The left end has the extension in Rule S. The right end is clamped since two $\gamma$ angles occur. By (1) the cover has only $b,c$, so its final angle $\beta$ means $C_1$. That final run $H'$ has width $m'\le m-1$ and cost at most $u+1$ by a shift or elementary reset. Its last slant matches by Rule S. The remaining $\beta$ makes this a reflected match. At its terminal point $Z_0$ the $i$ letters $B_1$ of the column are precisely a new transposed row. The first obstructed slant $Y_i Z_i$ is present, so the obstruction passes to $Z_i$ through at least $m+i-1\ge m'+i$ more steps. Since $(u+1)+m'+i\le e$, the smaller-$m$ assertion contradicts this.

**Case $m=1$.** Examine the first transverse endpoint $Z_0$ of the ordinary description of $H$. Its two $\gamma$ angles exclude a wall or straddle there. An initial mirror at the transverse $b$ of $H$ would supply a third $\gamma$, leaving only $\beta$ for the new column, impossible. Thus $Z_0$ is a first alignment of a bridge, possibly after shifts. Its opposite word along $B$ has at most $u$ letters $C$ and ends in $C_1$ or $C_2$. A last $C_2$ would contribute $\alpha$. This excludes an initial $\gamma$ on the column as before. An initial $\alpha$ would then leave $2\beta$ beside that $C_2$'s transverse $b$, contradicting the consequence of §4. Indeed the total to the alignment is at most $u+1\le e$.

The word therefore ends in a run $J$ of $C_1$ along $B$ facing $C$ of width $d\le u$ with an elementary start by §3. In particular $d+i\le e$. If $q>0$ the first $B_2$ of the column is the standard last down cell of $J$. The two $\gamma$ angles already present, the terminal $\beta$ and this $\gamma$ exhaust $2\pi$, and the two slants there are sides of length $a$ on the same ray.

At $Z_q$ there is a run along $B$ facing $C$ with matched terminal slant. For $q=0$ it is $J$ itself, with a clamp at the two $\gamma$ angles. For $q>0$ take the strip of §3 supported by $J$ through $q$ levels. It gives a pure $c$ cover since the initial allowance for extension was zero. The last point is clamped by the diagonal straddle if $q=i$ and by the continuing column otherwise. If $q=i$ the available angle from $W$ to $-B$ is $\alpha+\beta$. If $q<i$ the next $B_1$ has side $cD$, leaving $\alpha+2\beta$ between $D$ and $-B$. A terminal $\alpha$ in either case gives a $\beta$ neighbor across its $b$ and is the prohibited reversed $C_1$ of the early conflict lemma, with $d+q\le e$. Thus the cover ends in $\beta$. Its terminal $C_1$ run has width at most $d$ and cost at most $q$. It matches by Rule S. In the case $q=i$, the $W$ line differs from that terminal slant, of direction $\pi+\alpha-\beta$ at the endpoint, so the clamp applies there too.

For $q=i$ the match is impossible since the available $\alpha+\beta$ leaves only $\alpha$ after the terminal $\beta$. For $q<i$ that match must be reflected, leaving a single $\alpha$ between it and the $cD$ of the first $B_1$ of the tail. This $\alpha$ tile opposes the $cD$ with $b$, or with $c$ whose own transverse $b$ is opposed by the $c$ of the reflected match. The latter has the matching property by Rule D. The elementary transposed test, condition 2, now applies to the whole $B_1$ tail of length $i-q$. The obstruction at $Z_i$ is inherited through at least that many steps, a contradiction. This proves the special test.

### Which mirrors need support?

For a run in directions $A,B$ let $C$ be the reflection of $A$ about $B$. In a sequence of consecutive mirror pairs across successive $bB$ edges, the mirrors have vertices
$$
 P_j,\quad P_{j+1},\quad P_j+cC,\qquad P_j=P_0+jbB.
$$
Here the opposite bank of the segment of $bB$ steps is supplied by the up cells they mirror. Thus their last slant is exactly the slant of a transposed row with steps $bB,cC$. We need to exclude a non-$a$ opponent at its terminal $P_i$ only when a cover of width at least $e$ remains after $i$ shifts. If the original cost is $u$, this needs $u+i\le F-e<e$. We call a mirror supported if this transposed test is available through those indices. The following list will justify every use of support.

* A line of $cC$ on a boundary, an opposing $b$ start, or an opposing $c$ start with an elementary transverse neighbor suffices by the elementary test and Rule S. At the apex the central mirror, if present, has its $c$ on the exterior. An opposite $c$ tile on the other side of the first step has its transverse $b$ on the exterior.
* After a reflected slant with a straight continuation the three $\alpha$ sectors comprise the new up cell and two intervening angles. If the new transverse $b$ is mirrored, its mirror is in the middle. The last $\alpha$ opposes the mirror's $c$ by $b$ or by $c$ with its transverse $b$ opposed by the $c$ of the reflected slant match. This gives the elementary test.
* On a turn from paired banks, a mirror across the new transverse $b$ would be the first outgoing $\alpha$ on the other bank. A standard match on that bank puts $b$ against the mirror's $c$. For a reflected match there are three $\alpha$ angles there. The second either puts $b$ against that $c$ or has $c$ and an $\alpha$ neighbor across its own $b$ from the third. The same argument holds when shifting at a bridge alignment ending in $C_1$, since that $C_1$ has its slant matched. At an early alignment ending in $C_2$, §4 rules out an elementary start on reversing it. Thus after a shift the angle adjacent to the new $b$ is $\beta$, as will also follow in §6.
* At a turn after a reflected match on the followed bank, name the old directions $A,B$ as in the special test. The new up cell uses $bA,cB$. If the next $\alpha$ across $cB$ uses $cB,bC$, and this $bC$ is mirrored, that mirror uses $bC,cD$. Its successive mirrors are exactly the special transposed row at $Y$. If the preceding run had cost $u$ and width $m$, a later run of available width $N$ has $u+m+N\le F$. The tests through $i\le N-e$ have $u+m+i\le F-e<e$. The old history is ordinary because every earlier width is then less than $e$.

The special test is also used inside an opposite word after an initial $B_2$ block. Its precise support will be verified in §7.

## 6. Long rows and long supporting strips

This section proves the matching property through every tested width $k$ with $u+k\le F$ for a run with an ordinary history of cost at most $u$ and with the support just described if it starts with a mirror. Only initial mirrors and mirrors after shifts or resets of the types in §5 are used. When a mirror persists through $i$ whole shifts we retain the original support and charge those $i$ shifts to the cost, even though the short rule could start afresh. A newly created mirror after a genuinely new start must have its own support.

### A long horizontal cover

Consider $w$ successive top edges of standard down cells, a wall from $E$ toward $+A$ of length $wc$. Assume a clamp at the right and the least left extension to $L=E-lbA$ as in Rule S. The starting cost $h$ of the row just below satisfies
$$
 w\ge e,\qquad h+1+w\le F,\qquad h+1\le F-e<e . \tag{3a}
$$
Its left-end description comes from shifts of the original ordinary start or from an elementary reset. If the initial transverse endpoint $E$ is a first alignment of a bridge, that alignment has total cost, including its level, at most $h+1$. Hence §4 applies. By (1) the upper cover contains exactly $l$ copies of $b$, and cannot begin with one, by minimality of $l$ when positive. We verify the following three restrictions at $L$.

1. The first angle is not $\gamma$.
2. An initial $C_2$ run, read backwards, has its terminal slant clamped at $L$ and cannot have a standard down cell there.
3. An initial $C_1$ run has the matching rule through the first $w-e$ steps if $l>0$, and the ordinary short rule if $l=0$. If the entire cover is $C_1$, its start continues the ordinary description by a shift, with any required mirror support.

Use $A=0,B=\alpha$ and the occupied sector of the lower up and down cells $[\pi+\alpha,2\pi]$ at $E$.

**Overrun, $l>0$.** By §3 the vertical word at $E$ ends in $C_2$. Its reversal along $-B$ facing $-A$ has the initial transverse steps leading from $E$ to $L$. Before $L$ they are straddled. The consequence of §4 prohibits a second $\gamma$ on the upper side at $L$ beginning at angular distance $0,\alpha$ or $\beta$ from $+A$. Indeed if the reversed up cells reach $L$ they supply the first $\gamma$ below, and the proposed upper sector supplies exactly the additional zero-cost condition. This use is conditional on the cells being supplied. The first clamp has $l$ within the early budget. The three excluded sectors are exactly a first $\gamma$, a $\gamma$ opponent across a first $C_1$'s $b$, and a standard match of an initial reversed $C_2$. An overrun along the latter slant would be a line of direction $\beta$ with respect to $+A$. In the reversed directions $-B,-A$ it makes angle $\alpha-\beta$ from the first toward the second modulo $\pi$. This is the second forbidden additional condition, including the exterior straight sector if the slant is on the boundary. A target corner at $L$ would also be impossible. In that case the tested reversed up cell could never occur at level $l$, so the conditional additional test would hold vacuously, again contradicting §4.

**The transverse T-junction at $L$.** For an initial $C_1$, the exclusion of a neighboring $\gamma$ is insufficient by itself. A side can pass through $L$ along $B$. An exterior $b$ already gives an elementary start, as does a corner neighbor of angle $\alpha$ or $\beta$. It remains to handle the actual through side. Only $w-e$ steps will be needed. If every supplied initial chain of at most $w-e$ whole $b$ sides from $L$ toward $+B$ on the $+A$ bank ends at a straddle, Rule D applies through that width. The test is empty for $w=e$.

Otherwise let such a chain end at a clamp after $q$ sides, $1\le q\le w-e$. Return to the reversed vertical run at $E$ in directions $A'=-B$, $B'=-A$. Its transverse line to $L$ has straddles before step $l$. If shifts reach the tested up cell at level $l$, the through side at $L$ is horizontal in these reversed coordinates. It rules out a simultaneous slant straddle. The $q$ sides just found extend the lower bank toward $-A'=+B$ up to a clamp, exactly as required by condition 1 of Rule S. No shift past $L$ is possible. The through side occupies the half-plane toward $-A$ and the next reversed up cell would have to enter it. If the earlier shifts stop, there is no later test. Thus this reversed run has allowances $(e-q,q)$.

The bridge alignment at $E$ has total $T\le h+1$, so
$$
 T+q\le h+1+w-e\le F-e<e .
$$
This contradicts the strengthened consequence of §4. Hence there is no such chain to a clamp. This proves restriction 3 also for a transverse T-junction, without treating a partial edge at $L$ as a full one. A whole cover of $C_1$ is impossible here since $l>0$.

**Clamped at a bridge alignment ending in $C_2$.** That $C_2$ contributes $\alpha$ at $E$ and puts its $b$ along $-A$. A straight sector could only be horizontal and was excluded. The neighbor across that $b$ cannot be $\alpha$ or $\beta$ by §4, and thus is $\gamma$. This leaves only $\alpha+\beta$ at the beginning of the upper cover. A first $\gamma$ or a first $\beta$ with a standard matching $\gamma$ will not fit. A $C_1$ leaves a $\beta$ across its $b$. A slant straddle is excluded by the occupied half-plane.

**Clamped at a bridge alignment ending in $C_1$.** The angles $\gamma,\beta,\beta$ exclude every straight sector, which would leave $\alpha-\beta$. The vertical $C_1$ slant therefore matches by the short rule. An initial $\gamma$ in the horizontal cover would leave $2\alpha$ beside that slant, impossible for its match. An initial $C_2$ with reversed standard match would leave $2\alpha-\beta$. For a first $C_1$, the vertical match leaves one or three $\alpha$ sectors up to $+B$ on its bank, exactly as at a paired turn. Hence the neighbor is elementary and §5 supplies the mirror test if needed.

**Wall, transverse straddle or mirror.** A transverse wall or straddle leaves just $\alpha$ at the start. A whole upper row of $C_1$ then continues the same wall or transverse tests with a shift. In a mirror sequence the two $\gamma$ angles and the lower down cell's $\beta$ leave $\gamma$. The upper cover has no $b$ because $l=0$. A first $\gamma$ would therefore use $a$ horizontally and put $b$ against the previous mirror slant. A first $\beta$ leaves $2\alpha$ there, again putting a non-$a$ against that slant. Both contradict the transposed test of §5. The required index $i$ from the current mirror origin costs at most $h+1$ including its starting cost, so (3a) is sufficient. A first $C_1$ leaves $\alpha+\beta$, hence a non-$b$ start or a continuation of the mirror sequence. This proves the restrictions. A bridge with no alignment yet is covered by the transverse straddle case.

### Reading the other end

We need the cover when its final angle is $\beta$. We show it ends in $C_1$ and its maximal terminal run can be tested with the available width.

If the cover contains $a$, it has $w-e<e$ copies of $c$ by (1). Consider a first $A_2$ or $B_2$. Its $\gamma$ cannot be first by restriction 1. A preceding $A_1$ or $B_1$ gives two $\gamma$ angles. A preceding maximal $C_1$ run has a short start by restriction 3 or by the internal gaps $\beta,\alpha+2\beta$. Its match forces a following $\alpha$. A preceding $C_2$ run has a $\beta$ neighbor across its final transverse $b$ because the two letters have angles $\alpha,\gamma$ there. On reversal Rule D gives the standard match at the beginning of that run. It is clamped there by the line, or by restriction 2 at $L$. At $L$ this is forbidden. At any internal beginning the preceding letter would have to end with $\alpha$ by that standard match, impossible among $A_1,B_1,C_1$. Thus there is no $A_2$ or $B_2$. A final $\beta$ must be on $C_1$. Its run is internal, short and starts elementarily.

With no $a$, a final $\beta$ is already on $C_1$. An internal suffix of width at most $e$ has an elementary start by the same gap test. For an internal suffix of width at least $e$ the preceding prefix contains fewer than $e$ copies of $c$ since $w<f<2e$. The preceding first-letter argument applied just to that prefix excludes $B_2$. There are at most $w-e$ copies of $c$ in this prefix, as in the exchanged cover, so both calls to restriction 3 stay within its stated limit. A preceding $B_1$ gives a $\beta$ neighbor across the new $b$. A preceding $C_2$ leaves $\alpha+2\beta$ between the two $\alpha$ angles. If the neighbor across the new $b$ had angle $\alpha$, two $\beta$ angles would remain beside the old $b$. This gives the prohibited reversed standard match of the preceding $C_2$ run, by exactly the argument above. So the long internal suffix has a non-$b$ opponent and Rule D applies. The remaining possibility is an entire $C_1$ row, covered by restriction 3.

### Induction and strip use

For the run assertion induct on the current width $k$, allowing all the histories above and their subsequent shifts with $u+k\le F$. Widths at most $e$ use Rule S. A diagonal obstruction in a longer run first forces all internal matches by shorter prefixes. After an internal reflected match take the shorter suffix. Its elementary start has the support of §5 if mirrored. It inherits the obstruction. Otherwise all internal matches are standard and the tops give the wall of width $w=k-1$ just analyzed, with a clamp and final $\beta$ at its right from the diagonal straddle. Its terminal $C_1$ run inherits the obstruction. An internal one is excluded by Rule S or D. An entire row has width $k-1$ at cost at most $u+1$, with exactly the support described above. It contradicts the induction hypothesis. Thus the long run matches at every clamped terminal slant.

For a supporting run of width $m$ with cost $u$ and an initial $B_2$ block of length $s$ require $u+m+s\le F$. The strip construction of §3 now applies through all levels. At level $j$ the previous row costs at most $u+j-1$ and the wall width is at most $m$. Whenever its width $w\ge e$ we have (3a). A further $B_2$ gives the terminal $\beta$, hence a terminal $C_1$ run. It has internal matches by the run assertion just proved, Rule D or Rule S. An internal suffix of width $\le e$ with merely short support never grows in the subsequent strip, so it needs no long mirror argument. A whole-row shift preserves the tracked support. Taking the last suffix with standard matches resets after a reflection as before. At smaller widths use the ordinary short strip step. At the last level we need only the following conclusion when clamped on the right. The cover begins with a non-$b$ and contains at most $u$ copies of $b$. Indeed any extension is bounded by the initial allowance $u$, unchanged by a shift and reset to zero at a new elementary suffix. Minimality and (1) give the assertion.

## 7. All turns in the total budget

We now remove the short-width restrictions from the turn application. For the supporting run in §3 put $u,m$ equal to its initial cost and width, or zero for an unsupported $B_1$ start. The current bridge has width $k$. Require
$$
 u+m+k+h'\le F,\qquad h'\ge1.
$$
The claim remains that the new up cell has allowances $(h',u+k)$. When $m,k<e$, it suffices that the support has allowances $(F-u,u)$, and §3 proves it. Thus after a long run has been handled, later short turns require no new early history. If $m\ge e$ then $k<e$. The alignment word has no $a$. The only use of the supporting strip in §3 is the non-$b$ beginning and upper bound $u$ on its $b$ count, proved in §6. The same proof applies even if a predecessor on the horizontal cover now has length $a$.

It remains to treat $k\ge e$. Then $m<e$, all earlier widths are short and the support, when present, has an ordinary history. At the first alignment $j\le h'$ the opposite word has counts $(0,j,k)$ or $(f,j,k-e)$ by (1). It starts with $B_1$ or $B_2$ and cannot end with $b$, as in §3.

**Word containing $a$.** There are fewer than $e$ copies of $c$. Work up to the first $A_2$, or through the whole word if none. A maximal $C_1$ run has a short elementary start since the preceding letter ends with $\alpha$ or $\gamma$. Its internal end forces a following $B_1$. The earliest reverse strip test of §3 works unchanged on this prefix. In fact at the start of the reversed run the only preceding letter with end $\alpha$ can be $B_2$. Each such $B_2$ lies in the initial block since it cannot follow $A_1,B_1,C_1$ or a $C_2$ whose transverse $b$ would then have a $\beta$ neighbor. Thus the reverse strip argument applies with $d\le k$ and allowance $u+k\le F$. It already allowed a cover of $dc$ containing $a$.

A first $A_2$ cannot follow $A_1,B_1$ (two $\gamma$), $C_1$ (forced $\alpha$) or $C_2$ (forbidden $\beta$ neighbor). It would follow an initial $B_2^s$. The junction at $D_s$ has gap $\beta$, with an incoming horizontal $c$ from the last $B_2$. The short supporting strip of §3 has no $a$ on its upper cover, so this $\beta$ uses $c$ horizontally and ends a $C_1$ run. The strip gives a match at its terminal slant, clamped by the continuing vertical line. The $A_2$ puts its $b$ directly against this slant, impossible. Thus all $a$ letters are $A_1$.

**Word without $a$.** We justify the matching property even for long $C_1$ runs. Suppose there is a first maximal $C_1$ run with a clamped but unmatched terminal slant. Its width $N$ is greater than $e$ by Rule S. Its transverse $b$ must have a mirror by Rule D and the elementary gap test. The preceding prefix has fewer than $e$ copies of $c$. The preceding reverse strip argument therefore applies to that prefix, including to a $C_2$ run immediately before the proposed long run. A $B_1$ before it would give a $\beta$ neighbor. A $C_2$ before it would leave $\alpha+2\beta$ between the two $\alpha$ angles. The mirror's $\alpha$ then forces a forbidden $\beta$ neighbor at the old $b$. Thus it follows an initial $B_2^s$.

Use directions $A,B,C,D$ of §5, with $A$ the horizontal support direction and $B$ the bridge direction. At the top of this initial block the incoming $B_2$, the long run and its mirror have three $\alpha$ angles on the bank, leaving two $\beta$ angles. The horizontal cover of the short support ends in $\beta$, hence in a $C_1$ run $H$ along $A$ facing $B$. Its width $m'\le m$ and cost $u'\le u+s$ follow from the supported strip. Its terminal slant is clamped by the vertical line, and the other $\beta$ shows that its match is reflected. The long run uses $cB,bC$ and its mirror $bC,cD$. This is precisely the special transposed test of §5 with preceding run $H$. For every needed index $i\le N-e$,
$$
 u'+m'+i\le u+s+m+k-e\le F-e<e .
$$
Thus the long run has the support required in §6, using $u+s+m$ as the cost bound at that start and $u+s+m+N\le F$. Its clamped terminal slant matches after all. This proves the required property for all maximal runs. The full reverse strip test now applies to the entire word, since it uses no short bound on the reversed width other than $d\le k$ and $u+k\le F$.

In either word the terminal $C_1,C_2$ cases are now exactly the angular tests of §3. A terminal $A_1$ contributes a second $\gamma$ at the alignment, excluding every straddle. If the shift occurs, the new neighbor cannot be a $\gamma$ since it and the old terminal $\gamma$ would lie in the same half-plane. Thus it is elementary. This finishes all turns. No bridge with both $m,k\ge e$ is possible within the budget.

## 8. The actual walk

Let the four apex rays in order be $L,R,S,K$. Reflect if necessary so the middle tile uses $cR,bS$. The other bank of $cR$ has a $b$ start or a reflected $c$ with its transverse $b$ on the exterior. The initial $bS$ has a non-$b$ opponent or a mirror with its $c$ on the exterior. Thus both initial tests have the support of §5.

Follow consecutive up cells along one inner direction $A$ facing the other $B$. At the start of a run after $v$ steps we need the matching property through width $F-v$. The followed start has allowances $(F-v,v)$, possibly stronger. If the width to be tested exceeds $e$ the earlier history is ordinary, with mirror support as described in §5. Indeed the earlier total is then $<F-e<e$. Across the initial $c$ the other bank starts with $b$ or a reflected up cell having an elementary start. For a long test on that bank we verify its mirror support at the turn below.

Consider an actual endpoint after $v+k\le F$ steps. It is interior by §1. On paired runs Rule P forces the two matches and the split at the forward ray. If the opposite bank has already started $b$, (1) gives a straight sector on that line and the followed slant is clamped. The required matching property on each bank is Rule S or §6. Thus an outgoing $\alpha$ tile lies between $+A$ and $+B$ on the followed bank. Its $c$ side either continues along $A$ or turns along $B$. Its other side is $b$. The next step is a whole side in the target by actual incidence, irrespective of subdivision on its opposite bank.

At a turn, inspect the new $cB$. In a one-angle gap the opposite tile is the standard down cell giving a $B_2$ start. In a three-angle gap the next $\alpha$ starts a $B_1$ or puts $c$ opposite $cB$. In the latter case the third $\alpha$ supplies an elementary neighbor across that tile's $b$. If that $b$ is mirrored and a long test is needed, this is the special reflected-last-slant configuration of §5. Its preceding width plus starting cost is at most $v+k$. The required index bound is $i\le F-v-k-e$. The initial opposite-bank assertion is preserved. A straight continuation of a paired run either stays paired or begins an opposing $B_1$.

For the followed start at the turn, the new transverse $bA$ continues the old line. If both banks matched up to this junction, the opposite outgoing $\alpha$ gives the elementary start, supported as in §5. Otherwise take the bridge from the first opposing $b$ on the old run. For a $B_1$ start its width is at most $k$ and no support is used. A $B_2$ can occur only at the beginning of that run. Its supplying standard down cell came from the previous turn, with supporting cost plus width at most $v$. The bridge and support thus cost at most $v+k$. For $v+k<F$ take $h'=F-v-k$ in §7. Its inequalities hold, and its extension allowance is at most $v+k$. If a future test needs width greater than $e$, this bridge and support were short, hence produce an ordinary history. If there is no further positive depth to test, the already forced next step suffices. These alternatives exhaust both banks and all turns.

Beginning with the central $c$ and applying this argument at each depth at most $F$ forces a step to depth $F+1=f$. This proves the prefix theorem.

## 9. Consequence for the prescribed pair

The theorem holds under $r>g$, without any upper restriction on $r<1$. If $2e^2>f^2$, the base depth is less than $f$, contradicting containment. Equality is impossible. Otherwise the prefix ends at an interior tile vertex of depth $f$. Its remaining height is $f(1-2r^2)>0$. Apply the whole-side descent and the grid-free direction proof in the accompanying note. The resulting nonempty list of positive drops is forbidden by its arithmetic Lemma B. This proves the proposed Theorem A, $e^2+ef<f^2$, using the local proof above in place of the previous height and axis inputs G1 and G2. No inference about other target shapes follows without a separate reduction.

## Sources and correspondence

For clarity, the scopes in the originals differ. Paliy denotes the target of legs $Mfc$ and base $Me(3f^2-e^2)$ by $T_M(e,f)$.

* BAND proves $Mb\ge f(e+1)$ for integral $M>0$. Its short walk by itself need only pass index $e$. APEX starts with $M=2$, $3e>f$ and a specified mismatch for its corner conclusion. Only the local principle of APEX §2 is reconstructed here.
* HEIGHT_BOUND argues by contradiction from $M\ge2$ and $Mb<f^2$, so its global conclusion is only $Mb\ge f^2$. LONG_RUN also assumes $2e^2>f^2$. The present proof rederives the local steps without these upper-sector assumptions. It uses $2e>f$, $\beta<\alpha$ and the local total bound $F=f-1$. LONG_TURN permits $2e>f$ in the short-support case. The support needed after a long run is checked separately in §§6–7.
* AXIS starts with $M=2$ and $g<r<1/\sqrt2$. With $D=\lfloor 2b/f\rfloor$ it forces $f$ steps on one axis and $t$ on the other with $0\le t\le D-f<2e-f$. That stronger conclusion is unnecessary. MIRROR_FULL's leg theorem assumes $M=2$, $3e>f$ and uses corner inputs. Only the local transposition idea is needed here.

The following linked manuscripts of Denis Paliy are pinned to the same revision. The present proof is a reconstruction in the beta setting, with a single stopping rule. No priority is claimed for the local rules, the mirrors or the height method of those manuscripts.

* [APEX §2](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/APEX.md) for the standard-cell rule and the relation to the earlier corner-run work of Bonfioli. [BAND §§1–4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BAND.md) for the short run, supported turn and path. [LONG_RUN §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/LONG_RUN.md) separates the depth and extension bounds.
* [HEIGHT_BOUND §§1–4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/HEIGHT_BOUND.md) for the early conflicts, the special reflected support and the initial cost test. [MIRROR_FULL §§1–3](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/MIRROR_FULL.md) for the exchanged lengths. [HEIGHT_BOUND §§5–8](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/HEIGHT_BOUND.md) and [LONG_TURN §§1–5](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/LONG_TURN.md) for the mixed and unmixed covers.
* [AXIS](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/AXIS.md) obtains a stronger location in the middle range by tracking two counters. The prefix used here ends when their **sum** reaches $f$. No continuation after that time is needed. The earlier small-height contradiction is never assumed. The grid-free proof also avoids any hypothesis from CORNER_BLOCK.

The allowance form of the third conflict in §4 and the transverse T-junction argument in §6 make explicit the extra test needed when the leftmost transverse edge has no corner neighbor. This is a written proof for further checking. The finite checks and partial Lean formalization in this package do not constitute a formal verification of the geometric arguments.
