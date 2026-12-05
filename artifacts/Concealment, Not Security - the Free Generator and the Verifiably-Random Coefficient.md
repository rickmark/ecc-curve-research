# Concealment, Not Security: the Free Generator and the Verifiably-Random Coefficient

Dec 5, 2026 · @Rick Mark · working draft

A continuation of *[An Undisclosed Generation Procedure in the SEC 2 Prime Koblitz Curves](An%20Undisclosed%20Generation%20Procedure%20in%20the%20SEC%202%20Prime%20Koblitz%20Curves.md)* (Nov 11, 2026) and its *[Addendum](Addendum%20Computational%20Checks%20on%20the%20SEC%202%20Koblitz%20Residues.md)*. Those papers reconstructed how the four SEC 2 prime Koblitz curves were made and recorded one shared value behind all four generators. This paper takes the next step the December 2–4 disclosures invited: it compares that family against the NIST verifiably-random curves and asks what the phrase "verifiably random" can and cannot guarantee. It supersedes the concealment argument previously folded into the [December 4 note on the P-256 claim](../context/p256-schneier-claim-2026-12-04.md), which now points here.

The conclusion is a claim about assurance, not about any curve's hardness: **a verifiably-random coefficient paired with a freely-chosen generator can conceal structure but cannot secure against it.** It remains a provenance and rigidity argument, labeled as the researcher's conjecture where it goes past what the parameters force. In a prime-order group a chosen generator is not by itself a known discrete-log trapdoor, so nothing here is a demonstrated break.

## What the earlier papers established

Halving each generator — computing H = ((n + 1) / 2) · G so that 2H = G — and reading x(H) showed the same core value on all four prime Koblitz curves, across four different fields and group orders:

| Curve | x(G/2) | Bits |
| --- | --- | --- |
| secp160k1 | 0x48ce563f89a0ed9414f5aa28ad0d96d6795f9c62 | 159 |
| secp192k1 | 0x554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66 | 187 |
| secp224k1 | 0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63 | 166 |
| secp256k1 | 0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63 | 166 |

`tools/scan_small_curves.py --show-constant` extracts the shared value by a nibble-aligned decomposition `x(G/2) = A·2¹⁵⁶ + B·2⁴ + C`:

| Curve | A (high framing) | B (shared) | C (low nibble) |
| --- | --- | --- | --- |
| secp160k1 | 0x4 | 0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6 | 2 |
| secp192k1 | 0x554123b7 | 0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6 | 6 |
| secp224k1 | 0x3b7 | 0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6 | 3 |
| secp256k1 | 0x3b7 | 0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6 | 3 |

`B = 0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6` is 38 hex digits, about 152 bits, and is **bit-for-bit identical on all four curves**. A matching of a 152-bit value across four independently-chosen generators is a roughly 2⁻¹⁵² event by chance. `A` is a short per-curve high framing and `C` a single per-curve low nibble — the adjustments the field width and the curve equation force around a shared body. The Nov 11 papers reported this as a residue of a generation procedure run once and reduced per curve, and stopped there: on its own it demonstrates that the generator was *chosen*, not that it is *exploitable*.

This paper is about what that contrast means when it is set beside the curves that were supposed to have an answer for their provenance.

## Two ways to build a curve's public constants

SEC 2 and the NIST suite ship two families built on opposite principles.

| | Koblitz "k1" family | NIST verifiably-random "r1" family |
| --- | --- | --- |
| Curves | secp160k1, secp192k1, secp224k1, secp256k1 | P-192, P-224, P-256 (and P-384, P-521) |
| Coefficient a | 0 | −3 |
| Coefficient b | small prime in {3, 5, 7} | a full-width value derived from a hash: `r·b² ≡ a³ (mod p)` with `r = SHA-1(SEED)` |
| Seed | none published | a 160-bit `SEED` published |
| Generator G | undocumented; no derivation in the standard | undocumented; no derivation in the standard |
| Entropy in the public constants | almost none (`a = 0`, tiny `b`, no seed) | large (hash-derived `b`) |

The k1 curves carry almost no entropy in their stated parameters: `a` is zero, `b` is a one-digit prime, there is no seed, and the Nov 11 papers show the generator is the only place a designer's free choice could live. The r1 curves are the opposite: a large, hash-derived `b` from a published seed, which is the family's whole claim to being generated honestly.

## What "verifiably random" verifies, and what it leaves free

The r1 story is an audit trail for one coefficient, and only that. Two gaps keep it from being a guarantee that the curve was not chosen.

- **The seed pins `b`, not the seed's provenance.** The procedure forces `r·b² ≡ a³ (mod p)` with `r = SHA-1(SEED)`, so `b` is checkable against the seed. But a designer who knew a weak curve class could grind seeds — one 160-bit `SEED` after another, each a fresh SHA-1 output and a fresh `b` — until the derived curve landed in that class, then publish the winning seed as a nothing-up-my-sleeve constant. An unexplained 160-bit seed with no stated derivation is exactly what such a search produces. This is the standard rigidity critique of the NIST curves (Bernstein and Lange, SafeCurves, https://safecurves.cr.yp.to/rigid.html).
- **The seed pins only `b`; the generator is free.** The base point `G` sits outside the procedure, chosen at will with no published derivation. Even taking the seed at face value, the verifiable story covers the curve coefficient and stops there. The generator — the object the Nov 11 papers reconstruct for the k1 curves — is undocumented on the r1 curves too.

So "verifiably random" demonstrates only that `b` follows from a seed. It does not show that the seed or the generator was honest. secp256k1 ships no seed at all: SEC 2 gives it no verifiable-randomness derivation, so its generator provenance is reconstructable only after the fact, which was the work in the earlier papers.

## The conjecture: what the seed may protect

This section is the researcher's open conjecture, offered as a reading of the provenance gap and not a demonstrated mechanism.

- **The free choice of `G` is the lever.** A selector with any criterion for an advantageous generator could choose `G` to meet it and publish it. Nothing in the procedure derives or records `G`, so a chosen-`G` curve is indistinguishable from an honest one on the public record.
- **The hashed `b` may protect the seed, not the user.** Making `b` a checkable function of the seed draws scrutiny toward a clean derivation and away from the seed itself — the one input no one can account for, and the only place a trapdoor in the coefficient could live. On this reading the random-looking `b` launders attention rather than conferring trust.
- **Conclusion.** Without a nothing-up-my-sleeve justification for *both* `G` and `b` — and, behind `b`, for the seed — "verifiably random" excludes only an un-hashed `b`, a form of tampering no one would attempt. It is useless as an assurance against the two inputs that remain free.

Three caveats keep this a conjecture rather than an accusation.

1. In a prime-order group a freely chosen `G` is **not** by itself a known discrete-log trapdoor; all generators are equivalent under the group law. This is a provenance and rigidity gap and a "cannot be ruled out" argument, not a demonstrated break. (See message 124 of the main transcript.)
2. The archive's own `tools/scan_small_curves.py` finds no unusually small or structured generator on the r1 curves. Scanning `G/k = [k⁻¹ mod n]·G` for `k = 1…4000`, the closest any coordinate comes to 0 or `p` is 177 bits (P-192), 210 bits (P-224) and 240 bits (P-256) — an ordinary random-walk profile. That is no evidence of an *exploited* choice, only of an unexplained one.
3. The contrast does not make the k1 curves cleaner. They carry no seed and no nothing-up-my-sleeve derivation at all — a thinner provenance story, not a stronger one.

## Exposed on the thin curves, concealed on the thick ones

The two families turn the conjecture into a concrete asymmetry, and this is the central point of the continuation.

The Koblitz family was built with almost no entropy, so any structure placed in the generator has nowhere to hide. It does not hide: the 152-bit constant `B` above is bit-for-bit identical across four different fields and orders, a signature visible precisely because `a`, `b` and the absent seed leave no cover for it. `tools/scan_small_curves.py` reproduces this on its own, with no secp256k1-specific knowledge beyond the domain parameters: the inverse scan `G/k` drops at `k = 2` from 255 bits to 166 bits on secp256k1 — an 89-bit jump in a single step — landing on exactly the published `x(G/2)`.

The r1 curves are the opposite construction, and the scanner shows the expected null there:

| Curve | Inverse `G/k`, first records | Forward `k·G`, floor over ~10⁵ k |
| --- | --- | --- |
| P-192 | 187 → 186 bits (of 192) | ~238 bits |
| P-224 | 223 → 221 → 219 bits (of 224) | ~238 bits |
| P-256 | 255 → 254 → 251 bits (of 256) | ~238 bits |
| secp256k1 | 255 → **166** at k = 2 | ~234 bits |

On the r1 curves `x(G/2)` is an ordinary full-width coordinate (P-256: `0x2afa386b…`, 254 bits), and no shared value appears at any small scalar across P-192, P-224 and P-256.

Here is why that null is not reassurance. A large, hash-derived `b` is exactly the entropy that would let a chosen generator carry the same kind of structure *without* ever surfacing a visible shared constant. The r1 scan is what one would observe whether the r1 curves are clean or whether a large random `b` is functioning as cover. A thick, random-looking coefficient does not demonstrate the absence of a chosen generator; it only removes the thin-curve accident that would otherwise reveal one.

So the sharpest form of the thesis: **a verifiably-random `b` paired with a freely-chosen `G` can only conceal, not secure.** Verifiable randomness in the coefficient is an assurance only if the generator is pinned as well. With `G` left free, the honest-looking `b` excludes nothing an attacker would have attempted, and its one remaining function is to make a chosen generator indistinguishable from an honest one. The Koblitz curves are not the worrying case for being *more* suspect — they are the case where minimal entropy left the fingerprints visible; the r1 design is the one that could conceal the same fingerprints.

## What this is and is not

This is a statement about what "verifiably random" can and cannot rule out, not a security verdict on any curve. The prime-order caveat holds throughout: a chosen generator in a prime-order group is a provenance gap, not a trapdoor, so none of the above shows P-256, secp256k1 or the Koblitz curves to be weak.

It is also not a claim that a P-256 result and a secp256k1 result are the same thing. P-256 is a verifiably-random curve with `a = −3` and no complex-multiplication structure of the kind that defines the k-family; the Koblitz curves are CM curves by Q(√−3) with the undocumented generation procedure the earlier papers reconstruct. The December P-256 discussion bears on this archive by family — both are 256-bit curves outside the approved CNSA set — not by identity. What this paper adds is orthogonal to which curve was named: it is about the design principle the two families share, that the generator is undocumented in both.

## What would move this from inference to evidence

Unchanged from the correlation and P-256 notes: a specified map, its inputs and assumptions, a reproducible extraction step, and an accounting of runtime, memory and precomputation. Neither the shared-constant observation, the rigidity critique, nor the December disclosures supplies that for P-256 or for secp256k1. Until one does, the honest statement is the one this paper makes — that a free generator cannot be certified by a hashed coefficient, not that it has been shown to hide anything.

## Reproduction

Every figure here regenerates from the published SEC 2 and NIST parameters with the archive's scanner:

```sh
python3 tools/scan_small_curves.py --curve kfamily --scalar-probe   # the shared constant B at k = 2
python3 tools/scan_small_curves.py --show-constant                  # the A·2¹⁵⁶ + B·2⁴ + C decomposition
python3 tools/scan_small_curves.py --curve rfamily --direction both # the r1 null, both directions
python3 tools/scan_small_curves.py --curve k1 --direction inv       # secp256k1's k = 2 drop to 166 bits
```

This is a working draft.
