# Erdős 634 · A height obstruction at beta scale two

**Author: Ivaj**  
**Research manuscript · 28 December 2026**

For primitive integers $0<e<f$, suppose an isosceles triangle with legs $2f^3$ and base $2e(3f^2-e^2)$ is tiled by congruent triangles with sides $ef,f^2-e^2,f^2$. The proposed necessary condition is

$$
\boxed{e^2+ef<f^2}.
$$

This permits reflections and arbitrary T-junctions. The main argument encodes the height still available at one vertex of the apex walk. A linear functional turns a vanishing integer polynomial into an integer. An exact six-interval certificate puts the same integer strictly between one and two.

## Results and limits

* [Theorem A and Lemma B](PROOF.md) give the geometric implication and the independent arithmetic obstruction. The geometric implication uses Paliy's height, axis, forced grid and direction-cost arguments. Their exact hypotheses and role are listed in [REFERENCES.md](REFERENCES.md).
* [Theorem C and Corollary D](COUNTS.md) apply the bound to $4p$ for primes $p>11$ with $p\equiv11\pmod{12}$ and $12p$ for primes $p>11$ with $p\equiv1\pmod{12}$. Each series has infinitely many exclusions beyond the previous band and quartic tests. The $4p$ reduction and the negative-norm counting method are due to Denis Paliy.
* [Proposition E](COUNTS.md) gives **678 global exclusions** in a specified comparison up to one million. The sample contains 1109 counts. We also find 172 classical positives and 259 counts with another possible representation. No decision for the latter follows from this audit.
* **668 was already excluded by Vico Bonfioli.** It appears [separately](data/known.csv). The [other 677 counts](data/without_prior_verdict.csv) have no earlier global verdict located in the [stated search](REFERENCES.md#scope-of-the-prior-result-search). This qualification includes 28 counts with a [different beta pair](data/other_beta_pairs.csv) in Bonfioli's registry. No priority is claimed.

For example, $3756=12\cdot313$ forces $(e,f)=(12,19)$, which gives $e^2+ef-f^2=11$. In contrast, eliminating $(28,43)$ at 19052 still leaves $(23,42)$. The unrestricted problem and 6859 remain unresolved here.

These are written deductions from cited results, some at manuscript level. Neither a human review nor a Lean verification of the new argument is claimed. The arithmetic checks do not verify the input geometry. Decidability, shape bounds and general counting criteria are prior work.

## Reproduction

Use Python 3.10 or newer in this directory. Only the standard library is needed. No network access or repository checkout is required for the mathematical calculations.

```sh
python3 -B audit.py
python3 -B audit.py --full
```

The first command verifies the manifest, interval and direction coverage, the identity of the recorded triples, and the classification of all 4641 representations of the 678 numbers. It checks the complete CSV of 677 qualified cases. It reads existing trace entries. The second command additionally runs the two polynomial checks, the two independent enumerations, the residue analysis and the prime scans. These five original programs and their outputs are preserved in [certificates](certificates). Their messages and field names are in Spanish. See [the file guide](DATA.md).

To compare the five original public records with this list, use an existing local copy of [Bonfioli's snapshot](https://github.com/ElVec1o/erdos634_primes_and_N200/tree/3680042ed966dd9b1ad052950b1e971fb2236e95) with its original line endings. No third-party database is bundled.

```sh
python3 -B audit.py --catalog /path/to/erdos634_primes_and_N200
```

The catalog check validates Git blob IDs before comparing the rows. It is independent of the sign checks. For Git checkouts [the attributes file](.gitattributes) prevents line-ending changes to the exact byte sequences in the manifest.

## Authorship and AI disclosure

Ivaj is the sole listed author. OpenAI Codex (GPT-6) developed the proposed argument, wrote the manuscript and code, examined the cited statements, and performed the computational checks under Ivaj's direction. Both arithmetic implementations were prepared with AI assistance. Their agreement is an algorithmic cross-check. It is not independent human refereeing. External results retain their original authorship.
