# The 677 counts and the formal checks

The prescribed beta exclusion remains conditional on the apex-walk inputs in Part II. An assertion about all tilings of a given integer additionally needs the shape and scale classification and the family exclusions itemized in the archived COUNTS.md and REFERENCES.md. The 677 counts in the archived table have no earlier global verdict located in the stated comparison. No claim of priority or full solution of Erdős 634 is made.

## Which representations use which result?

The 677 integers have 4,637 stored representations. They include 1,725 theta, 1,639 double-angle, 198 W and 1,075 beta rows. Every beta row has scale two. A separate scan of $3f^2-e^2=N/t^2$ recovers those rows in the revision check. The archived $N/4$ are squarefree, so $t=1,2$ exhaust the scales and $2f^2<N/t^2$ bounds the scan.

| Reason in the original route | Main | Other | Total |
|:-----------------------------|-----:|------:|------:|
| Lower band $3e<f$ | 0 | 189 | 189 |
| G1, $2e^2>f^2$ | 0 | 176 | 176 |
| G2 and Lemma B, $J=24$ | 398 | 0 | 398 |
| G2 and Lemma B, $J=27$ | 279 | 33 | 312 |
| All beta representations | 677 | 398 | 1,075 |

The main pair in each row passes the previous quartic comparison. All main ratios lie between $89/144$ and $143/218$ inclusive. Thus every one of the 677 counts needs a geometric input in the strict middle range in this proof. The 176 high-ratio alternatives occur for 168 distinct counts. The 28 prior records for different beta pairs concern alternatives below the band. The 677 consist of 211 cases in the $4p$ series, 71 in the $12p$ series and 395 others. Bonfioli's 668 is separate. The unchanged evidence for Lemma B covers exactly 477 triples.

## What Lean verifies

Height634.lean uses Lean 4.12.0 and Std. It proves arithmetic inequalities for the interval merge, disjoint population bounds given their sums, the two budgets and their combination, the span calculation, the short $c$ cover and nonintegral base depth, the three descendant congruences, several current and parity steps, and the following divisibility and separation argument.

For a list of coefficients of $A$ in descending order put $t_k=Q\mathcal L(X^k)$. Choose a positive common denominator $Q$ through the degree in use. In the integral $U$ basis, $\mathcal L((X-r)X^k)$ is integral. Hence $fQ$ divides $ft_{k+1}-et_k$. With a Bézout witness for $e,f$, Lean proves that vanishing of the homogenized evaluation implies $fQ\mid Q\mathcal L(A)$. For the final combination take $x_s=Q|F_s(r)|/D(r)$, $y_s=2r x_s+\sigma_s Q\mathcal L(F_s)$. Enlarge $Q$ to clear all denominators. Then $\sum x_s=fQ$ and $\sum y_s=Q\mathcal L(A)-2\eta_2 fQ$. Lean excludes $x_s<y_s<2x_s$ for all terms under these hypotheses.

The basis change, sum identities, certificate signs, tilings, incidence tree, exterior reductions and classification are outside that formal proof. The package includes the proof sources, scoped CSV and reproduction commands. Ivaj is the listed author. OpenAI Codex (GPT-6) assisted with the argument, writing and checks. This revision has no independent human certification.
