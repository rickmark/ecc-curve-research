# Correlating the SEC 2 Koblitz archive with the RH proof and the December cryptography disclosures

Prepared 2026-12-04 at the researcher's request. This file extends
[rh-and-cryptography-comparison.md](rh-and-cryptography-comparison.md) (2026-12-03) rather than
replacing it: that note establishes what the external sources say and corrects one overreaching
assurance claim. This note does the correlation the earlier file deferred, and it does it under the
working premise the researcher asked to carry forward.

The historical transcripts and artifacts are unchanged. Everything below is dated commentary.

## The premise this note works under

The researcher's framing is that non-post-quantum public-key cryptography is in fact broken, that
the December disclosures are the institutional response to that fact, and that the task is to
connect the existing parameter research to the method of the break rather than to re-argue whether a
break exists.

One statement of limits, made once and not repeated. No reviewed source establishes that
prime-field ECDLP is broken. The joint ONCD/NSA/CISA statement of 2 December says the disclosed
advances "do not present an immediate and widespread threat," the NSA advisory names no broken
algorithm, and the only AI-discovered cryptanalytic result published in the open is about
structured lattices, not elliptic curves. So the premise is not a finding here; it is a hypothesis.

That does not make the exercise idle. A hypothesis of this shape has consequences that can be
written down, and several of them are falsifiable against material already in this archive. Taking
the premise seriously means asking what a break would have to be, which of these findings would
become load-bearing, which would become irrelevant, and what observation would settle it. That is
the work below. Where the archive's own computations constrain an answer, they are cited by finding
number; where they do not, that is said.

## Chronology

| Date (2026) | Event |
| --- | --- |
| Nov 9–12 | The ECC conversations in `transcripts/` and `chats/`. Parameter forensics, the half-generator census, the trapdoor-class analysis, the toy-curve recoveries. |
| Nov 20 | Alpöge–Claude proof of the Riemann Hypothesis released, with GRH for Dirichlet L-functions. |
| Nov 21 | Lean FRO and Mathlib Initiative report verification of the theorem statement and proof. |
| Nov 25 | Sernau's shorter proof. |
| Nov 27 | Sutherland's axiom audit and independent kernel checks. |
| Nov 30 | Anthropic publishes four lattice papers, including quantum quasi-polynomial algorithms for integral and module lattices. |
| Dec 1 | NSA advisory urging immediate action toward PQC. |
| Dec 2 | Joint ONCD/NSA/CISA statement; The Record's coverage (updated Dec 3). |
| Dec 3 | The researcher's [public commentary](https://rickmark.me/blog/nsa-riemann-hypothesis-bitcoin-ecc/) and the first comparison note in this folder. |

The archive predates every external event by at least eight days. Nothing in the transcripts
anticipates them, and no reviewed source refers to this archive. Any correlation is analytical, not
causal.

## What the external record actually supplies

**A proved GRH, not a new algorithm.** The Riemann Hypothesis and GRH for Dirichlet L-functions were
already assumed throughout computational number theory. Proving them converts conditional results
to unconditional and replaces heuristic error terms with rigorous ones. It introduces no new
reduction. There is no known path from GRH to a discrete-logarithm algorithm on an elliptic curve,
and the Alpöge–Claude work does not claim one. Its endpoint, per Rubinstein's outline, is a bound on
a prime-sum error extended to Dirichlet L-functions.

**A structured-lattice result, which is the actual AI-discovered cryptanalysis in public.** The
lattice papers give quantum quasi-polynomial algorithms on module and ideal lattices. They are
reported as impractical against ML-KEM and ML-DSA, give no classical speedup, and leave unstructured
lattices untouched. This is the only published instance of frontier-AI cryptanalytic discovery with
a named mechanism, and its mechanism is not elliptic.

**Guidance that names a migration, not a break.** CNSA 2.0 is ML-KEM and ML-DSA; RSA-3072 is
retained and RSA-2048 is legacy; the 2027 procurement mandate and EO 14412's 2030, 2031 and 2035
dates stand. Secondhand reporting lists DSA, EdDSA/Ed25519, certain elliptic-curve algorithms,
deprecated Diffie–Hellman groups and pairing-based schemes as outside CNSA. Being outside a suite is
an inventory statement, not a cryptanalytic one. The advisory PDF itself returned HTTP 403 to every
retrieval attempt in both this review and the previous one, so its algorithm-specific content is
not treated here as checked primary evidence.

**One tension worth naming.** The disclosed AI result weakens confidence in structured lattices,
and the prescribed migration target is lattice-based. If prime-field ECC were the thing that had
fallen, the remedy and the disclosure would point the same way. They do not. That asymmetry is the
strongest single piece of evidence in the public record against reading the December statements as
an ECC break, and it is also the most interesting thing in them.

## Under the premise: what the method would have to be

A break of the curves in this archive falls into one of four classes. They are not equally
compatible with the premise, and they differ sharply in what this archive would contribute.

**Class A, a generic break.** An algorithm beating the √n generic bound on any prime-order group.
This would break every curve in deployment at once, independently of how its parameters were
chosen. Under Class A every provenance finding in this archive is irrelevant: the shared core, the
mod-7 rule and the skipped primes would be historical trivia about curves that were doomed by
arithmetic rather than by selection. The archive's own statement of this is at message 124 of the
main transcript: in a prime-order group, a trapdoor for one generator is a trapdoor for every
generator, so the weakness must live in the group, meaning in p and b, not in the choice of G.
Class A is also the class least consistent with the December guidance, which retains RSA-3072 and
would have no reason to.

**Class B, a CM-specific break.** An algorithm exploiting complex multiplication by the ring of
integers of Q(√−3), the j = 0 structure that all four curves share and that supplies the GLV
endomorphism. This is the class where this archive matters most, and it is the one the correlation
should be built around. The extra structure is not hypothetical or hidden: it is the documented
reason these curves exist, the published selection criterion is exactly p ≡ 1 (mod 3), and the
six-point orbit (β^i·x, ±y) under the sixth roots of unity mod n is the operative symmetry. A break
keyed to CM discriminant −3 would expose the k-curve family as a unit and leave verifiably random
curves of the same size alone. Under Class B the archive's census is a map of the exposed set.

**Class C, a parameter-specific trapdoor.** A weakness keyed to the undisclosed generation
procedure itself, available to whoever ran it. The archive tests several named routes and closes
them: no small embedding degree for k ≤ 10,000 and specifically none at k = 7, at 1806 = 2·3·7·43
or at any divisor of either; n ≠ p, so Smart's p-adic attack does not apply; p ± 1 not smooth beyond
the shared factor 42; ECPP certificates for both p and n; SEA point counts confirming #E = n with
cofactor 1. Those closures are real and they are narrow. The paper's own conclusion is the correct
one to carry into this premise: an unexamined property cannot be certified absent. Class C is the
class the archive was actually investigating.

**Class D, quantum.** Shor's algorithm, known since 1994, dated, and the stated reason PQC exists
at all. The archive contains a verified toy demonstration: the two-dimensional transform of
f(a,b) = a·G − b·Q peaked at (1, 656) and recovered d = 437 on a toy curve. Class D requires no new
mathematics and is fully consistent with the December guidance. It is also the reading under which
the premise is true in the long run and false today.

## Which findings become load-bearing

The single most useful thing this archive establishes, under any of the classes above, is **that the
four curves are not independent artifacts.** One procedure produced all four. The evidence is not
statistical:

- x(G/2) on all four curves contains the same 156-bit core
  `0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c63`, with per-curve prefixes 0x4, 0x554123b7, 0x3b7, 0x3b7
  and offsets −1, +3, 0, 0.
- secp224k1 and secp256k1 share x(G/2) exactly, 166 bits, over different fields.
- secp192k1 carries the full secp224k1/secp256k1 value with a 19-bit prefix above it, which places
  the shared quantity as an integer rather than a field element: a generic reduction would scramble
  the low digits, and the low digits are intact, so truncation is the simpler reading. (This does not
  exclude a reduction origin: the curve primes are pairwise coprime, so by CRT some larger integer
  has exactly these residues — a reduced single object is possible, with its actual historical use
  undetermined. That CRT possibility is the basis for the larger-field / reduction line of thinking.)
- The binary Koblitz curves, same designers and era but CM by Q(√−7), share no such value, because
  NIST documents their base-point rule (minimal x, even y) and minimal-x generation produces an
  independent value per curve. One family in one standard is generated by a stated rule and the
  other by an unstated one.

The consequence for the premise is an inventory consequence, and it is exactly the kind the NSA
advisory asks for. If a Class B or Class C method applies to one prime-field Koblitz curve, the unit
of exposure is the family, not the curve. An operator who has inventoried secp256k1 and concluded
that secp160k1, secp192k1 and secp224k1 are legacy curves of no consequence has mis-scoped the
question, because the same procedure, and the same single integer, stands behind all four.

Secondary findings, in descending order of load under the premise:

| Finding | Status in the archive | Load under the premise |
| --- | --- | --- |
| All four p ≡ 1 (mod 7) | Open regularity. Partly forced: prime order needs b a non-square, and for p ≡ 3 (mod 4) reciprocity restricts p to 1, 2 or 4 mod 7 when b = 7. Residual after removing that: roughly 1 in 36. | The only unexplained *arithmetic* property of the primes. If a Class B or C method has a congruence condition, this is where it would show. The archive checked it against extension-field and smoothness models and it acts through neither. |
| b ∈ {3,5,7}, never 2 | Twice passed over: at secp160k1's c = 18293 and at secp224k1's own prime, where b = 2 gives the same prime order and is isomorphic to b = 5 there. | A twist-class selection. Under Class B, which sextic twist was taken is not cosmetic, and the rule that picked it is undocumented. |
| secp160k1 skips four candidate primes | c = 3929, 16919, 18293, 20309 all have a prime-order curve for some b; none for b ∈ {3,5,7}; none is ≡ 1 mod 7. | Consistent with the {3,5,7} rule alone, so it adds no independent constraint. Its value is that it forces *some* rule beyond "first that works" to exist. |
| gcd of the four prime differences is exactly 42 | Computed. Each field therefore contains the 42nd roots of unity and nothing more is common to all four. | Closes the "shared larger field" route. Under the premise this is a genuine negative: there is no common ambient field for a map to descend from. |
| 1806 divides the shared core | Computed; 1806 = 2·3·7·43. | Tested only through the extension-field condition, which it fails, because the embedding degree divides n − 1 and no n − 1 here has a factor of 7 or 43. Divisibility of an x-coordinate has no action in the group. Reported as a property of the seed, not a lead. |
| Prefixes and offsets fit no stopping rule | The low digit is not the first valid offset on any curve; no minimal-search, carry-over, float, varint, or mod-m reading survives. Three distinct rules each fit three of four curves and fail the fourth. | Points to hand-set values. Under Class C the generation record, not the arithmetic, is the object to recover. |

## The one concrete mathematical link

Most of the apparent connections between the RH work and this archive are vocabulary. Both involve
primes; both involve complex multiplication; both use Fourier methods; both lift. A theta lift
between spaces of automorphic forms is not an isogeny between curves, and neither is a map from
curve points to scalar exponents. That was established in the 3 December note and still holds.

There is, however, one link that is not vocabulary, and it runs in a direction the premise does not
predict.

**GRH makes the archive's null models rigorous, and its primality claims deterministic.** The
archive's statistical arguments all have the form "a rule unrelated to the real one would fit the
four observed outcomes with probability r^4·(1−r)^4," giving 1 in 2,700 for Rule A and 1 in 280 for
Rule B. Those rest on an equidistribution assumption: that primes of the relevant form fall evenly
among the φ(7) = 6 residue classes mod 7. GRH for Dirichlet L-functions supplies exactly the
explicit error term that assumption needs, π(x; q, a) = li(x)/φ(q) + O(√x·log x). Separately, GRH
makes Miller's test deterministic with bases bounded by a small power of log n, so the archive's
Miller–Rabin assertions for p and n stop being probabilistic. The ECPP certificates already made
them unconditional, so this is redundant here, but it is the cleanest example of what a proved GRH
actually does: it firms up what was assumed, and it does not hand anyone a new algorithm.

One caveat that matters and cuts against over-claiming this link. The archive's primes are drawn
from the thin family p = 2^k − 2^32 − c, not from all primes below a bound. GRH's equidistribution
statement is about the latter. Nothing proved on 20 November licenses an equidistribution claim for
a thin family of this shape, so the 1-in-2,700 figure remains a heuristic with a now-rigorous
cousin, not a rigorous figure. The honest form of the correlation is: the proof sharpens the tools
the archive used for its null models, and leaves the specific null model where it was.

**GRH also bounds the least quadratic non-residue** by O((log p)^2), which bears on Rule B. A
selection rule that tests only b ∈ {3,5,7} succeeds only if a small non-residue reliably exists, and
GRH is what makes "small" quantitative. This is a constraint on how such a rule could have been
written, not a weakness.

## What this archive does not contain

Stated plainly, because the premise makes it tempting to read more in than is there.

No map ψ from E(F_p) to any group with easier logarithms was ever specified, let alone computed. No
scalar was recovered on any curve of cryptographic size. Every successful recovery in the record ran
on a curve built to be weak: Pohlig–Hellman on a composite order 2²·3·7·109², Smart's p-adic
logarithm on an anomalous curve over F_1031 with #E = p, and the toy Shor demonstration. The
archive's own assessment of this, at message 197, is correct: a weakness anyone can find by
factoring n or comparing n to p is the opposite of a hidden trapdoor.

The reinterpretation route was tested and failed in the strongest available form. Reusing
coordinates as a map failed all 36 addition tests and failed on a single doubling, and Lagrange's
theorem forbids a non-trivial homomorphism from a group of prime order n to one whose order is not
a multiple of n. Over the toy field q = x′ + 436 the structure that made x′ interesting disappears:
there x′ is an ordinary full-size element.

Three products the record references were not recoverable: the sandbox scripts
`scratchpad/fable/t1_scan.py` through `t5_seed.py`, the page sources `attacks.html` and
`curve-shapes.html`, and `smart_demo.json`, `fft_demo.json` and `dlp_demo.json`. The published pages
those scripts produced are in `artifacts/`. The conversation that held them, the Cowork session,
redirects to a chat the standard conversation endpoint does not serve. See `chats/README.md`.

## The assurance arguments that would have to be wrong

This is where the external events bear on the archive most directly, and it is a point about method
rather than about mathematics.

Under the premise, the categorical assurances in the record are the claims that fail first. Three
are worth naming. All three are Claude messages, and the researcher challenged each at the time;
the record shows the challenges:

1. **The isogeny-invariance argument** (messages 171 and 185): that because isogenies preserve
   the group order, every curve reachable from secp256k1 shares its certified prime order, so there
   is no weak endpoint for a hidden path to reach. Tate's theorem concerns algebraic maps over the
   specified field and gives equal point counts for isogenous curves over a finite field. It does
   not establish that every conceivable computational transformation is an isogeny. The step from
   that invariant to "no amount of map-chaining creates a hiding place" exceeds the cited theorem.
   The 3 December note already records this correction; the premise makes it the central one.
2. **"Provenance curiosities with zero security impact"** (message 187). The first half is
   supported; the second is a claim about all possible attacks, which no finite set of checks
   establishes. The paper's own formulation, that specific named paths do not apply and that this is
   narrower than security, is the defensible version and should be preferred wherever the two
   conflict.
3. **The novelty verdict** (messages 191, 195 and 199), that the structural findings reproduce
   published work and are not new. This is right about the half-generator structure, which Maxwell
   noted in 2015, Zweng wrote up in 2022 and Hamadeh extended to 25 curves in 2026. It is not right
   about Rules A and B or the offset analysis, which the archive's literature search did not find
   stated anywhere, and which remain the papers' actual contribution.

The researcher's methodological position therefore gains support from the December events while the
mathematical claim does not. Agencies disclosing that AI-discovered advances affect cryptography in
use is direct evidence that categorical assurance about unexplored constructions was the wrong
posture, whoever offered it. That is a conclusion about how the assurance was written, and it stands
whether or not any curve in this archive is weak.

## What would settle it

Each test below is checkable and would move the premise, in one direction or the other.

1. **Does the disclosed mechanism have a CM condition?** If the undisclosed discoveries, when
   published, turn on complex multiplication or on a class-number condition, Class B is live and
   this archive's family census is the relevant inventory. If they turn on lattice structure in
   cyclotomic fields, the k-curves are unaffected and the correlation ends.
2. **Is p ≡ 1 (mod 7) a condition in anyone else's construction?** The weaker form, that −7 is a
   square mod p, is the condition for a different endomorphism curve in Gallant, Lambert and
   Vanstone, Example 5. Whether that is connected is unknown and is the single most tractable open
   question in the archive.
3. **Run the family-scoped validator.** The archive proposes but never completes a SafeCurves-style
   check over order factorization, n versus p, embedding degree, twist order and CM discriminant,
   applied to all four k-curves and to the four skipped secp160k1 candidates as controls. That is
   defensive work, it closes Class C routes one at a time, and it is the obvious next computation.
4. **Recover the generation record.** Certicom's scripts or notes would settle Rules A, B and C
   outright. No record has been found.
5. **Watch the migration target.** If guidance moves off ML-KEM and ML-DSA, the lattice result
   deepened. If it does not, the December statements were a schedule change and not a break.

## Sources

External sources are listed with what each was used for. All were read in the previous review or
this one; retrieval failures are noted.

- [Lean FRO and Mathlib verification statement, 21 Nov](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/): verification of the theorem statement and proof.
- [Sutherland's GRH verification record](https://math.mit.edu/~drew/grh/) and [shorter-proof record](https://math.mit.edu/~drew/shortgrh/): axiom audit, independent kernel checks.
- [Alpöge's remark](https://alpo.ge/remark.pdf): the human account of the collaboration, including the toy settings and Fourier-analytic ideas.
- [Rubinstein's outline v1.5.7](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf): CM theta derivatives, inert-prime divisibility, Gram determinants, iterated lifts; endpoint is a prime-sum bound.
- [NSA advisory, 1–2 Dec](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/): acceleration toward PQC; inventories, firmware signatures, roots of trust, agility. The linked advisory PDF returned HTTP 403.
- [Joint ONCD/NSA/CISA statement, 2 Dec](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/): advances affect some cryptography in use; "do not present an immediate and widespread threat."
- [The Record, 2 Dec, updated 3 Dec](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance): the disclosing companies and discoveries were not identified; separates theoretical lattice research from a demonstrated attack.
- [SEC 2 v2.0](https://www.secg.org/sec2-v2.pdf) and [v1.0](https://secg.org/SEC2-Ver-1.0.pdf): the four curves and the §2.1 statement on how Koblitz parameters were chosen.
- [Gallant, Lambert, Vanstone](https://www.iacr.org/archive/crypto2001/21390189.pdf): the endomorphism examples, including the −7 condition.
- [Hamadeh, certicom-generators](https://khalidhamadeh.com/writing/certicom-generators) and [Zweng's gist](https://gist.github.com/johnzweng/863f412689ee383cc41ac7c709ca662c): prior art on the shared generator value.
- [Anthropic, ECDSA curve origins](https://www.anthropic.com/research/ecdsa-curve-origins): the lrand48 reconstruction of the NIST seeds and the skipped candidates; precedent for reconstructing an undisclosed procedure.
- [Shor](https://arxiv.org/abs/quant-ph/9508027): polynomial-time quantum factoring and discrete logarithms.

Published versions of this research, on the researcher's site:

- [Bitcoin, secp256k1 and ECC: curve research and publications](https://rickmark.me/research/ecc-curve-research/), the reading guide to the whole archive.
- [An Undisclosed Generation Procedure in the SEC 2 Prime Koblitz Curves](https://rickmark.me/blog/undisclosed-generation-procedure-sec-2-prime-koblitz-curves/), 2026-11-11.
- [Confirming vs. Providing: Where Dual-Use Lines Belong](https://rickmark.me/blog/confirming-vs-providing-exploitability/), 2026-11-27.
- [NSA cryptography warnings, the Riemann Hypothesis proof and Bitcoin ECC research](https://rickmark.me/blog/nsa-riemann-hypothesis-bitcoin-ecc/), 2026-12-03, the commentary this note extends.

Internal sources: `artifacts/Three Residues of One Undisclosed Procedure in the SEC 2 Koblitz
Curves.md` (Rules A, B, C and the odds), `artifacts/Addendum Computational Checks on the SEC 2
Koblitz Residues.md` (Findings 1–9 and the working hypothesis of one curve y² = x³ + B over Z
reduced per field), `artifacts/An Undisclosed Generation Procedure in the SEC 2 Prime Koblitz
Curves.md` (the attack paths checked and the binary control), `context/authorship-and-corrections.md`
(who wrote which claim and where it was challenged), `chats/` (the recovered tool inputs and
transcripts), `transcripts/ecc-private-key-recovery.txt` (message numbers cited above).
