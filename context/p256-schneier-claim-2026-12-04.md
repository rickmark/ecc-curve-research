# The December 4 P-256 claim and what it does and does not touch in this archive

Prepared 2026-12-04 at the researcher's request, after the December 2 agency disclosures and the
[December 3 comparison](rh-and-cryptography-comparison.md) and [December 4 correlation](correlation-2026-12-04.md)
notes. Like those, this is dated commentary; the historical transcripts and artifacts are unchanged.

## What was claimed

On December 3, Bruce Schneier added a short note to Schneier on Security:

> I just heard from a reliable source that ECC P-256 was broken.

He qualified it in the same edit:

> (Remember that cryptographers have a different definition of "broken" than normal people do.) I
> don't know the details (and they matter), but other things are safe (for now). So that matches
> the collective hunches of the cryptographers.

In the cryptographers' sense, "broken" can mean weaker than expected rather than practically
attackable in deployed systems. The claim is unconfirmed: no named source, no details, no proof,
no cost estimate.

## What the agencies did and did not say

The NSA's December 2 advisory and the joint ONCD/NSA/CISA statement do not name P-256. The joint
statement assesses that recent advances "do not present an immediate and widespread threat" to
cryptography in use. The reading that named P-256 is an inference from the advisory's inventory,
which lists as outside CNSA 2.0/1.0: DSA, elliptic curves other than P-384 or P-521 for ECDH or
ECDSA, EdDSA, deprecated Diffie–Hellman groups and pairing-based cryptography. Schneier and,
separately, Filippo Valsorda read that exclusion as implicating 256-bit elliptic curves (P-256,
and through EdDSA, Ed25519 and Curve25519). Being outside an approved suite is an inventory
statement, not a demonstrated break.

## Why this is not, by itself, about the curves in this archive

**P-256 is not secp256k1.** They are different curves protecting different things. P-256
(secp256r1 or prime256v1), from the verifiably random "r1"/"v1" NIST family, is generated from a
published seed with a ≠ 0; it is the workhorse of TLS and most web public-key infrastructure, and of
passkeys/FIDO2 (ES256) and platform keystores such as Apple's Secure Enclave. The curves this archive
examines — secp160k1, secp192k1, secp224k1 and secp256k1 — are prime-field Koblitz curves from the
"k1" family, with a ≡ 0 and the undocumented generation procedure the papers reconstruct; secp256k1
secures Bitcoin, Ethereum and many other blockchains. The NSA advisory keeps only P-384 and P-521 for
ECDH/ECDSA, so both 256-bit curves fall outside the approved set. Schneier's source named P-256, not
secp256k1, and no agency has named either.

**A name-slip reading, stated without overstating it.** Because secp256k1 is so widely deployed and
the k1/r1 names are easily confused, a secondhand "P-256" could in principle be a loose reference to a
256-bit curve generally, or a slip for secp256k1. The sourced text says P-256 and nothing in it
requires that reading; it is speculation, recorded only because the distinction decides whether these
curves are in scope at all.

So the claim bears on this archive by family, not by identity:

- **If the mechanism is generic** (Class A in the [correlation note](correlation-2026-12-04.md)), a
  break that reaches P-256 would reach any prime-order 256-bit curve, secp256k1 included, and every
  provenance finding here would be beside the point. This is also the class least consistent with
  the agencies retaining RSA-3072 and P-384/P-521.
- **If it is CM- or parameter-specific** (Classes B and C), P-256 and secp256k1 are not in the same
  bucket: P-256 is a verifiably random curve with a ≠ 0 and no complex-multiplication structure of
  the kind that defines the k-family. A method keyed to CM by Q(√−3) or to the Koblitz generation
  procedure would not be evidenced by a P-256 result, and a P-256-specific break would not transfer
  to the Koblitz curves.
- **If it is quantum** (Class D), it is the long-known case and names nothing new about either curve.

The advisory's exclusion of "elliptic curves other than P-384 or P-521" does cover secp256k1, so the
family this archive studies is inside the set the guidance tells operators to migrate off. That is an
inventory consequence, consistent with the archive's own point that the four Koblitz curves are one
family produced by one procedure. It is not a published statement that the Koblitz curves are broken,
and it names no mechanism.

## "Verifiably random" verifies less than it sounds

P-256's "r1" family is the one with a published generation story, so it is worth stating what that
story does and does not guarantee. Two gaps turn it into an audit trail rather than a guarantee that
the curve was not chosen.

- **The seed pins `b`, not the seed's provenance.** The procedure requires `r · b² ≡ a³ (mod p)`
  with `r` from `SHA-1(SEED)`, so `b` is checkable against the seed. But a designer who knew a weak
  curve class could grind seeds — one 160-bit SEED after another, each a fresh SHA-1 output and a
  fresh `b` — until the derived curve landed in that class, then publish the winning seed as a
  nothing-up-my-sleeve constant. An unexplained 160-bit seed with no stated derivation is exactly
  what such a search produces. This is the standard NIST-curve rigidity critique (Bernstein and
  Lange, SafeCurves, https://safecurves.cr.yp.to/rigid.html).
- **The seed pins only `b`; the generator is free.** The base point `G` sits outside the procedure,
  chosen at will with no published derivation. Even taking the seed at face value, the verifiable
  story covers the curve coefficient and stops there — the generator, the object this archive
  reconstructs for the k1 curves, is undocumented on the r1 curves too. In a prime-order group the
  choice of `G` is not itself a discrete-log trapdoor (see the main transcript's message 124), so
  this is a provenance gap, not a demonstrated break.

The upshot: an output of a hash whose input is unjustified, plus a generator chosen freely, leaves
"verifiably random" demonstrating only that `b` follows from a seed — not that the seed or the
generator was honest. It is the same "what chose these exact values" question this archive raises for
the k1 curves, arriving on the family that was supposed to already have an answer. secp256k1 ships no
seed at all: SEC 2 gives it no verifiable-randomness derivation, so its generator provenance is
reconstructable only after the fact, which is the work in these papers.

## A hypothesis: what the "verifiably random" seed may protect (conjecture)

Added at the researcher's request, 2026-12-05, and flagged as his open conjecture, not an
established result. It is a reading of the provenance gap, offered as a question worth taking
seriously, not a demonstrated mechanism.

The P-256 family's "verifiably random" generation pins the coefficient `b` to `SHA-1(SEED)`
(via `r·b² ≡ a³ mod p`) but leaves two inputs unjustified: the 160-bit seed has no stated
derivation, and the generator `G` is chosen at will, outside the procedure entirely. The
hypothesis joins these:

- **The free choice of `G` is the lever.** A selector with any criterion for an advantageous
  generator could choose `G` to meet it and publish it; nothing in the procedure derives or
  records `G`, so a chosen-`G` curve is indistinguishable from an honest one on the public record.
- **The hashed `b` may protect the seed, not the user.** Making `b` a checkable function of the
  seed draws scrutiny toward a clean derivation and away from the seed itself — the one input no
  one can account for, and the only place a trapdoor could live. On this reading the
  random-looking `b` launders attention rather than conferring trust. This is unlike the k1 curves,
  which ship no seed at all and so make no such claim to launder.
- **Conclusion.** Without a nothing-up-my-sleeve justification for *both* `G` and `b` — and,
  behind `b`, for the seed — "verifiably random" is useless as an assurance: it excludes only an
  un-hashed `b`, a form of tampering no one would attempt.

Three caveats keep this a conjecture rather than an accusation:

1. In a prime-order group a freely chosen `G` is **not** by itself a known discrete-log trapdoor
   (all generators are equivalent under the group law), so this is a provenance/rigidity gap and a
   "cannot be ruled out" argument, not a demonstrated break.
2. The archive's own `tools/scan_small_curves.py` finds no unusually small or structured generator
   on the r1 curves. Scanning `G/k = [k⁻¹ mod n]·G` for `k = 1…4000`, the closest any coordinate
   comes to 0 or `p` is 177 bits (P-192), 210 bits (P-224) and 240 bits (P-256) — an ordinary
   random-walk profile. That is no evidence of an *exploited* choice, only of an unexplained one.
   (secp256k1, by contrast, drops to 166 bits at `k = 2`, reproducing its published `x(G/2)`.)
3. The contrast with the k1 curves does not make them cleaner. They carry no seed and no
   nothing-up-my-sleeve derivation at all — a thinner provenance story, not a stronger one, and the
   gap this archive exists to document.

## What would move this from inference to evidence

Unchanged from the correlation note: a specified map, its inputs and assumptions, a reproducible
extraction step, and an accounting of runtime, memory and precomputation. Neither Schneier's note,
the inventory inference, nor the agency releases supplies that for P-256 or for secp256k1.
