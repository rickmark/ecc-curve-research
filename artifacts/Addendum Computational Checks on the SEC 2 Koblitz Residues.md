# Addendum: Computational Checks on the SEC 2 Koblitz Residues

Extension to *Three Residues of One Undisclosed Procedure in the SEC 2 Koblitz Curves* ([researcher], Nov 9, 2026). Working notes, Nov 11, 2026.

## Purpose

This addendum records two computational checks run against the four prime-field Koblitz curves in SEC 2 (secp160k1, secp192k1, secp224k1, secp256k1). It covers where secp160k1 matches the other curves and where it does not. It also states a working hypothesis for the generation procedure.

## Method

For each curve, the half-generator G/2 was computed as ((n + 1) / 2) · G from the published domain parameters (p, b, G, n), with cofactor h = 1. Its x-coordinate was then compared across curves.

A second scan enumerated candidate primes of the form p = 2^160 − 2^32 − c for odd c up to the value secp160k1 uses (c = 21389). Each candidate had to satisfy all of the following:

- p is prime
- p ≡ 1 (mod 3) and p ≡ 1 (mod 7), i.e. p ≡ 1 (mod 21)
- for some b in {3, 5, 7}, the curve y² = x³ + b has prime order (orders found from the six sextic-twist candidates via Cornacchia, confirmed against random points)
- the shared seed x-coordinate X0 satisfies X0³ + b being a quadratic residue mod p, so a point with that x exists on the curve

## Finding 1: the half-generator x-coordinates

| Curve | x(G/2) | Bits |
| --- | --- | --- |
| secp160k1 | 0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62 | 159 |
| secp192k1 | 0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66 | 187 |
| secp224k1 | 0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63 | 166 |
| secp256k1 | 0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63 | 166 |

Observations:

- secp224k1 and secp256k1 have an identical x(G/2), even though they are defined over different fields.
- All four share the long tail ce563f89a0ed9414f5aa28ad0d96d6795f9c6, which supports the paper's claim of one shared seed value.
- secp192k1 contains the full secp224k1/secp256k1 value 3b78ce56... with a prefix (5541 2) in front of it and a final digit of 6 instead of 3.
- secp160k1 replaces the leading 3b7 with 4 and ends in 2 instead of 3. It is the only curve whose value is shorter than the common 166-bit form. That is consistent with the paper's statement that secp160k1 breaks the generator offset rule.

## Finding 2: the secp160k1 prime under the combined rules

With the criteria above applied together, the prime secp160k1 uses (c = 21389, b = 7) is the first and only qualifying candidate in the range scanned. No smaller c satisfies every condition. The seed x-coordinate also lands on the curve at that prime.

So under these combined criteria secp160k1's prime is not a skip. If the paper's count of five reflects separate criteria sets rather than prime order, this result marks the combined set as the one secp160k1 satisfies first.

## Finding 3: the four skipped primes under a wider search

With b widened to 1–30 and no mod 7 filter, four primes below secp160k1's qualify, so 21389 is the fifth workable prime, as the paper states. The order test was checked first and reproduces secp160k1's published n exactly. The scan covered c ≤ 60000 with p ≡ 1 (mod 3). For p ≡ 2 (mod 3), y² = x³ + b is supersingular with even order, so those primes can never qualify.

| c | Prime-order b values (1–30) | p ≡ 1 (mod 7) | Has b in {3, 5, 7} |
| --- | --- | --- | --- |
| 3929 | 12, 15 | No | No |
| 16919 | 11, 28 | No | No |
| 18293 | 2, 14, 18, 20 | No | No |
| 20309 | 17, 23, 26, 29 | No | No |
| 21389 (used) | 7, 12, 15, 19 | Yes | Yes (7) |

Every skipped prime fails both the b ∈ {3, 5, 7} rule and the mod 7 rule; 21389 is the first to pass both, and b = 7 is its smallest prime-order b. A rule of first prime with smallest b would have chosen c = 18293 with b = 2. The seed x-coordinate lands on several skipped curves (for example c = 18293, b = 18), so it is not the filter. From secp160k1 alone, the two rules cannot be told apart.

Standard engineering explains p ≡ 1 (mod 3), which enables the GLV endomorphism, and a preference for small b. SEC 2 states neither the mod 7 rule nor the exclusion of b = 2, and no reason for either has been found.

## Finding 4: the larger curves skip nothing

For secp192k1, secp224k1 and secp256k1, the prime each uses is the first prime of its form, p = 2^k − 2^32 − c, that has a prime-order curve for any b from 1 to 30. secp160k1 is the only curve with skipped primes.

| Curve | c used | Prime-order b values (1–30) | b chosen | p ≡ 1 (mod 7) |
| --- | --- | --- | --- | --- |
| secp192k1 | 4553 | 3, 11, 14, 20, 24, 26 | 3 | Yes |
| secp224k1 | 6803 | 2, 5, 6, 15, 18 | 5 | Yes |
| secp256k1 | 977 | 7, 12, 20, 23, 26 | 7 | Yes |

secp224k1 passes over b = 2, which gives a prime-order curve at its prime, and takes b = 5. This is a second, independent exclusion of b = 2, alongside c = 18293 for secp160k1.

One rule reproduces every prime and every b across all four curves: take the first prime whose curve has prime order for some b in {3, 5, 7}, and use the smallest such b. This rule alone accounts for secp160k1's four skips.

The mod 7 rule never had to reject a prime on the three larger curves, because each first workable prime already satisfies it. Part of this is forced by b = 7. Prime order needs b to be a non-square, and for p ≡ 3 (mod 4) quadratic reciprocity then restricts p to 1, 2 or 4 (mod 7); a scan of 55 prime-order b = 7 curves confirmed it. So secp160k1 and secp256k1 each land on 1 (mod 7) with chance about 1 in 3, while secp192k1 (b = 3) and secp224k1 (b = 5) have no such constraint and sit at about 1 in 6. Four of four by chance has odds near 1 in 320. That is suggestive, but not conclusive: the regularity remains unexplained.

## Finding 5: no extension-field weakness, and the binary control

The MOV/pairing condition for an attack through GF(p^k) is that n divides p^k − 1. This was tested for k = 7, for k = 1806 = 2·3·7·43 and all its divisors, and for 2·3·43 and its divisors, on all four prime curves. None holds. The embedding degree divides n − 1, and n − 1 has no factor of 7 or 43 on any curve, so no extension of degree divisible by 7 or 43 can ever be the embedding field. The degree-7 extension was checked in full: the group over GF(p⁷) contains the original subgroup unchanged, with small cofactors (for example 3529 for secp160k1) that are all ≡ 1 (mod 7) as the arithmetic forces. So the mod 7 regularity cannot act through an extension field, and no GF(p^k) weakness was found.

The binary Koblitz curves (sect163k1–sect571k1, identical to NIST K-163–K-571) are a useful control, since they come from the same designers and era but a different complex-multiplication field, Q(√−7). Their G/2 x-coordinates share no common value, unlike secp224k1 and secp256k1. NIST states the rule for these: the base point has minimal |Gx| with Gy even. That minimal-x rule explains the absence of a shared value, and the even-Gy half of it matches the y-convention observed on the prime curves.

The contrast is the point. The binary curves follow a documented base-point rule (minimal x, even y). The prime curves do not: their generators share a 166-bit value that minimal-x cannot produce, and SEC 2 documents no rule for it. Same designers, same era, one family documented and one not. This makes the shared-seed anomaly specific to the prime Koblitz family.

## Finding 6: the final digit of x(G/2) fits a counter, not an encoding

The x(G/2) values are not IEEE floats or LEB128. Their last hex digit fits an increment-until-on-curve search starting at …9c62 on three of the four curves; secp224k1 is the exception. Checks run Nov 12, 2026.

Each value in the Finding 1 table was first confirmed by doubling: 2 · (G/2) reproduces the published Gx on all four curves.

Encoding tests:

- Widths of 159, 166, 166 and 187 bits match no IEEE format (32, 64, 80 or 128 bits).
- The secp256k1 value was read as 64-bit doubles at every byte offset in both byte orders. Exponents scatter from e−307 to e+278, as random bytes would.
- The bytes show no LEB128 continuation-bit pattern, and the odd hex-digit counts give no natural byte framing.
- An identical 156-bit middle with a last digit that moves by 1 to 4 is integer arithmetic. A float or varint re-encoding would not preserve it.

Counter test: for each curve, the last hex digit d of its own x(G/2) was replaced by every value 0–f. A digit is valid when x³ + b is a square mod p, so a point with that x exists.

| Curve | Valid last digits | Digit used | Search from 2 | Fits |
| --- | --- | --- | --- | --- |
| secp160k1 | 0 1 2 3 6 c d f | 2 | 2 valid, no misses | Yes |
| secp192k1 | 0 1 6 7 9 a b e | 6 | 2, 3, 4, 5 miss; 6 hits | Yes |
| secp224k1 | 2 3 5 8 a c d f | 3 | 2 valid but not used | No |
| secp256k1 | 1 3 4 8 a b c f | 3 | 2 misses; 3 hits | Yes |

A start digit of 2 is the only ascending start that fits three curves. A start of 0 or 1 fails on secp160k1 and secp192k1, where 0 and 1 are both valid, and a start of 3 or more cannot reach secp160k1's 2.

secp224k1 breaks the simple rule: …9c62 is on the curve, yet …9c63 was used. One further rejection criterion would be needed there. Candidates not yet tested are the parity of y, whether y is a square, and properties of the doubled point.

The reading that the last digit is proportional to the prefix length is not supported. secp224k1 and secp256k1 share a digit, so there are only three distinct values, and any monotone story fits three points. secp192k1's 6 needs no prefix to explain it: four misses in a row is about a 1 in 16 event.

## Finding 7: "secp256k1 first" removes one exception and adds another

If secp256k1 was generated first and its finished value carried to the other curves, the secp224k1 exception in Finding 6 disappears, but secp192k1 becomes the exception instead. No single rule covers all four curves.

| Rule | Fits | Fails |
| --- | --- | --- |
| Each curve searches up from 2 with its own prefix | secp160k1, secp192k1, secp256k1 | secp224k1 |
| secp256k1 first, reuse its value where valid | secp256k1, secp224k1 | secp192k1 |

- The secp256k1 value …9c63 is on the secp224k1 curve, so a carry-over explains why secp224k1 did not stop at the valid …9c62.
- The same value is also a valid x on secp192k1, unchanged. A carry-over rule would have used it, yet secp192k1 carries the extra 55412 prefix and ends in 6.
- The 166-bit value exceeds the 160-bit prime, so secp160k1 cannot reuse it. Plain truncation to 160 bits gives 0x78ce…9c63, which is on the secp160k1 curve, but the value used is 0x48ce…9c62.
- A search over secp160k1's top hex digit does not land on 4. With a last digit of 2, the valid top digits are 0, 2, 3, 4, 8, a, b, d and e, so 4 is first in neither direction.
- secp160k1 ends in 2, the pre-increment base, not secp256k1's finished 3.

The last digit is now mostly accounted for. The open question is the prefix: 4, 3b7 and 554123b7. The low 12 bits of 0x554123b7 equal 0x3b7, so the secp192k1 prefix contains the secp224k1/secp256k1 prefix; secp160k1's 4 does not.

## Finding 8: the secp256k1 value is a GF(2) multiple of its own prefix

Read as a polynomial over GF(2), the secp224k1/secp256k1 value is an exact carryless multiple of its prefix 0x3b7. This is an unconfirmed observation: it holds for one value only and does not extend to the other two curves.

0x3b78ce56…9c63 = 0x3b7 ⊗ 0x1006f243cd0a20054ca81ff8e0052d73e9857e5d

- 0x3b7 = (x+1)³ · (x⁶+x³+1). The second factor is the ninth cyclotomic polynomial, Φ₃(x³), from x⁹+1 = (x+1)(x²+x+1)(x⁶+x³+1).
- The shared block ending in 0 leaves remainder 3 on division by 0x3b7, so 3 is the only final digit that makes the division exact.
- A random 156-bit block is divisible by 0x3b7 about 1 time in 512 (375 of 200,000 in simulation).

Final digits for which each factor divides the value:

| Curve | (x+1)³ | x⁶+x³+1 | Actual digit |
| --- | --- | --- | --- |
| secp160k1 | 7, 8 | none | 2 |
| secp192k1 | 4, 11 | none | 6 |
| secp224k1 / secp256k1 | 3, 12 | 3 | 3 |

It does not extend:

- The remainders mod 0x3b7 are 0xfa for secp160k1 and 0x13f for secp192k1. Dropping up to 63 bits from either end never brings them to zero.
- Taking the top k bits of each value as the modulus, for every k from 6 to 64 at any shift, gives one hit in total: 0x3b7 on secp256k1.
- No final digit makes x⁶+x³+1 divide the secp160k1 or secp192k1 value, so the trailing offset is not what hides the structure there. The prefix would have to differ as well.

Caveats:

- secp224k1 and secp256k1 share the value, so this is a single data point.
- Under the broad leading-slice search, about 0.7% of random values of these sizes show some hit, so the fair odds are nearer 1 in 140 than 1 in 512, before counting the other tests run in these notes.
- It competes with the counter in Finding 6 as the explanation of the final 3. One of the two is a coincidence.
- The cyclotomic factor echoes the cube roots of unity behind the j = 0 symmetry, but it lives in GF(2)\[x\] and was read from the bits of an x-coordinate. Nothing computed here connects it to GF(p).

## Finding 9: interpretations tested and ruled out

Four further readings of the x(G/2) values were tested on Nov 12, 2026, and none holds.

**IEEE doubles and "trailing = 3 + B".** Reading the first 16 hex digits of each value as a big-endian double gives about 5.29 × 10⁴² (secp160k1), 4.80 × 10¹⁰² (secp192k1) and 3.28 × 10⁻²² (secp224k1/secp256k1). These magnitudes only restate the first three hex digits (48c, 554, 3b7), and a double discards the final digit entirely. The relation "trailing digit = 3 + B" is circular: B is defined as the trailing digit minus 3, and the 3 is the fixed 12-bit width of a double's sign and exponent fields.

**Roots.** None of the values, nor the values ±1, is a perfect square, cube, 5th or 7th power. Leading digits match no √n or ∛n for n up to 39, nor π, e, φ or ln 2, beyond about 3 digits. In the field, x is not a square or cube root of any integer from 2 to 11, and x², x³, 1/x, √x, ∛x, y, 1/y, βx and β²x are all full-size. Residue status is inconsistent across curves:

| Curve | x is a square mod p | x is a cube mod p |
| --- | --- | --- |
| secp160k1 | No | No |
| secp192k1 | Yes | Yes |
| secp224k1 | Yes | Yes |
| secp256k1 | Yes | No |

**Decimal.** The shared block is a shift by 2¹⁵⁶, so the values have no visible structure in common in base 10.

**Remainder mod 7.** No natural quantity reduces mod 7 to the offset B = (−1, +3, 0, 0) on all four curves.

| Quantity mod 7 | secp160k1 | secp192k1 | secp224k1 | secp256k1 |
| --- | --- | --- | --- | --- |
| B (target) | −1 | 3 | 0 | 0 |
| Field size in bits | 6 | 3 | 0 | 4 |
| Curve coefficient b | 0 | 3 | 5 | 0 |
| Prime p | 1 | 1 | 1 | 1 |
| Group order n | 4 | 3 | 3 | 3 |
| Prefix | 4 | 6 | 6 | 6 |

Field size matches on three curves and fails on secp256k1. Across moduli 5 to 16, one relation fits all four: the final digit is congruent to (bit length of x − 1) mod 6. It is not a literal remainder, since mod 6 cannot produce secp192k1's 6, and the same search on random numbers yields a four-of-four fit in 24% of runs.

## Finding 10: the shared constant is a product of fields, not a field

The shared body of x(G/2) reads, in the nibble-aligned form `x(G/2) = A · 2¹⁵⁶ + B · 2⁴ + C`, like a digit sitting in a mixed radix, which invites the reading that `B` is itself a field element or a field modulus. It is not: `B` is composite in both rings where one might look, so no field of that size exists. Checks run Dec 5, 2026.

As an integer, `B = 0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6` factors as

```
B = 2 · 3 · 7 · 43 · 13217 · 147227 · 10701583 · 1003369105457 · 83266702588577
```

This is the same factorisation Finding 8 and the main paper report for the shared core, which confirms `B` (the 38-hex, ~152-bit value with the leading `8`) is the object they were describing, not the 37-hex tail. Its leading `2 · 3 · 7 · 43 = 1806` is the quantity tested as an extension-field degree in Finding 5. Because `B` is squarefree composite, there is no field GF(`B`); the ring ℤ/`B` is by the Chinese Remainder Theorem a product of nine prime fields, GF(2) × GF(3) × GF(7) × GF(43) × GF(13217) × GF(147227) × GF(10701583) × GF(1003369105457) × GF(83266702588577), which has zero divisors and is not a field.

Read as a polynomial over GF(2) (bit `i` → `xⁱ`, the Finding 8 reading), `B` factors into eight irreducibles of degree 1, 1, 3, 4, 16, 24, 50 and 52. It is therefore not irreducible, so it does not define the binary field GF(2¹⁵¹); GF(2)[x]/(`B`) is again a product of small binary fields, not a single one. The profile is unremarkable: a random 152-bit polynomial over GF(2) is irreducible about 1% of the time and averages about five irreducible factors, so `B`'s eight factors with small pieces present is the typical case, not a field signature.

The one binary-field echo is the irreducible factor `x⁶ + x³ + 1`, the ninth cyclotomic polynomial Φ₉(x), which divides the full secp224k1/secp256k1 value — the cube-roots-of-unity factor already noted in Finding 8 and tied to the j = 0 symmetry of CM by Q(√−3). But a small cyclotomic factor appears in a random polynomial of this size about 82% of the time, and nothing connects this GF(2)[x] factor to the prime field GF(p) the curve actually uses. It is suggestive of the j = 0 structure, not evidence of a hidden field.

So the "it looks like a field" reading resolves, in both ℤ and GF(2)[x], to "it is a product of small fields": a structural curiosity of the shared constant, consistent with the main paper's account of one value reduced per curve, and not a field, a modulus or a trapdoor. The prime-order caveat from the other findings is untouched.

## Interpretation

These results show undisclosed selection rules, not a weakness. Two of the choices have standard reasons. p ≡ 1 (mod 3) gives these curves complex multiplication by the ring of integers of Q(√−3), which makes group orders easy to compute and enables the GLV speedup. Its known security cost is about a √6 speedup to Pollard rho. Small b values are an ordinary efficiency preference.

Two regularities have no stated reason in SEC 2:

- the exclusion of b = 2 and the restriction to b in {3, 5, 7}
- every prime being ≡ 1 (mod 7)

No known mechanism turns either into a trapdoor. Note that b = 5 is not a Heegner number, so the b set is not explained by class-number-one fields.

## Working hypothesis

The regularities fit one curve defined over the integers, y² = x³ + B. Each SEC 2 curve would be its reduction mod p, with the specific b in {3, 5, 7} chosen as the sextic twist that has prime order. Since every prime here is 1 mod 3, each field has six twists of y² = x³ + b, and moving between b = 3, 5 and 7 corresponds to choosing a twist class. The seed point is a fixed integer x-coordinate, used wherever it lies on the selected twist.

This reduction reading has a mathematical footing but not a historical one. The curve primes are distinct and so pairwise coprime, so by the Chinese Remainder Theorem some larger integer has exactly the per-curve residues modulo each of them — one object reduced into each field is always possible, whatever the per-curve values turn out to be. CRT therefore establishes the possibility; it does not establish that the designers actually reduced a single object. Whether a modular reduction was really used is a separate question the published parameters do not settle, so the hypothesis stays a live possibility rather than a demonstrated fact. (This CRT framing of the reduction question was contributed by Kevin M.)

This concerns how the parameters were produced. On its own it does not imply a weakness in the discrete-log problem on these curves.

## Limits

- The scan assumed the prime shape 2^160 − 2^32 − c and covered c ≤ 60000 for the 160-bit curve.
- b was tested from 1 to 30 only.
- Group orders were picked from the six twist candidates by testing random points. This is reliable, but not a formal proof.
- For the 192-, 224- and 256-bit curves the scan stopped at the prime each curve uses.

## Open questions

- What are the paper's four criteria sets that the other curves satisfy and secp160k1 skips? Each one should be rerun against this scan.
- Is the mod 7 regularity a rule or a coincidence? It never rejected a prime on any of the four curves.
- What offset rule produces the differing prefixes and final digits of x(G/2)?
