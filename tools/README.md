# tools

Small, self-contained scripts that accompany the papers. Each is a probe you can re-run, not a
dependency of anything else in the archive.

The probes all scan the same "unusually small coordinate" question along a generator's orbit, in
two directions:

- **inverse** `G/k = [k⁻¹ mod n]·G` — the direction the generator-provenance question needs. It asks
  whether `G` is a small, round multiple *of* some structured point, i.e. whether a structured point
  `H` exists with `G = k·H` for small `k` (equivalently `H = G/k`). This is the primary scan.
- **forward** `k·G` — asks whether a small multiple of `G` lands on a structured point.

## scan_small_curves.py — seven curves, two modes

The general scanner. A per-curve table holds the domain parameters for the whole **prime-field
Koblitz family** — `k160` secp160k1 (`b = 7`), `k192` secp192k1 (`b = 3`), `k224` secp224k1
(`b = 5`), `k256` secp256k1 (`b = 7`; alias `k1`), all with `a = 0` and a small-prime `b` — and the
**NIST verifiably-random r1 family** — `p192`, `p224`, `p256`, all with `a = −3` and a hash-derived
`b`. Each clean generalized-Mersenne prime is written arithmetically (e.g. `k256 = 2**256 − 2**32 −
977`, `p256 = 2**256 − 2**224 + 2**192 + 2**96 − 1`); the irregular SEC Koblitz primes are literals.

**Startup self-check.** Before any scan or probe, every selected curve's generator is checked against
the curve equation `y² ≡ x³ + a·x + b (mod p)`. A failure aborts with a message rather than running on
bad constants. All seven shipped curves pass:

```
self-check: generator on curve y^2 == x^3 + a*x + b (mod p)
   k160 PASS  k192 PASS  k224 PASS  k256 PASS  p192 PASS  p224 PASS  p256 PASS
```

Two modes:

- **scan** (default) — for `k = 1, 2, 3, …`, watches a point whose x- or y-coordinate is *unusually
  small* (close to 0 or `p`, signed sense `min(v, p − v)`) and prints each new record. The inverse
  direction `G/k` is a full scalar multiply per `k`; the forward direction `k·G` is a single point
  addition per `k`, so it covers far more `k` per second.
- **`--scalar-probe`** — skips the walk and evaluates the specific scalars `f(n, k) = x(G/k)` for
  `k ∈ {2, b, b⁻¹}` plus `x(b·G)`, then (over the selected Koblitz curves) reports the longest common
  hex substring of their `x(G/2)` values — the half-generator "shared constant" check (below).
- **`--show-constant`** — decomposes `x(G/2) = A·2^(4·bhi) + B·2^(4·clen) + C` on nibble boundaries,
  where `C` is the low nibbles that differ across the Koblitz curves, `B` is the contiguous run of
  nibbles above them that is **identical on every curve**, and `A` is the per-curve high framing. It
  prints the low-aligned values, extracts `B`, and verifies the reconstruction and that `B` is the
  same integer on all curves (below).

### Usage

```sh
python3 scan_small_curves.py                                   # all seven curves, G/k scan, 10s each
python3 scan_small_curves.py --curve kfamily --scalar-probe    # the f(n,k) / shared-constant check
python3 scan_small_curves.py --curve kfamily --show-constant   # extract the shared constant B
python3 scan_small_curves.py --curve k1 --direction inv        # one curve, inverse scan
python3 scan_small_curves.py --curve p256 --direction both     # both directions
python3 scan_small_curves.py --direction fwd --seconds 60      # forward walk, time budget
python3 scan_small_curves.py --max 5000000                     # stop after this many k
python3 scan_small_curves.py --target-bits 200                 # stop early within 200 bits of 0/p
```

`--curve` takes a single key (`k160｜k192｜k224｜k256｜k1｜p192｜p224｜p256`) or a group
(`kfamily｜rfamily｜all`, default `all`); `--direction` takes `inv｜fwd｜both` (default `inv`).
Each scan record line is `k`, which coordinate (`x`/`y`), how many bits it sits from 0/p, and that
signed distance in hex. Pure Python, standard library only.

### Result (`--scalar-probe`): the half-generator shared constant, and a dead end for `b` as scalar

Running the probe over the Koblitz family makes the papers' central observation explicit. `f(n, 2) =
x(G/2)` embeds the **same fixed constant** on every k-curve, independent of the field prime and the
group order:

```
k160  x(G/2) = 0x48            ce563f89a0ed9414f5aa28ad0d96d6795f9c6 2
k192  x(G/2) = 0x554123b78     ce563f89a0ed9414f5aa28ad0d96d6795f9c6 6
k224  x(G/2) = 0x3b78          ce563f89a0ed9414f5aa28ad0d96d6795f9c6 3
k256  x(G/2) = 0x3b78          ce563f89a0ed9414f5aa28ad0d96d6795f9c6 3
shared substring: 8ce563f89a0ed9414f5aa28ad0d96d6795f9c6  (38 hex digits ≈ 152 bits)
```

The ~152-bit core appears verbatim in all four `x(G/2)` values (secp224k1 and secp256k1 are
*identical*, `0x3b78…9c63`), across four different fields and orders — the signature of a generator
chosen so that `G/2` lands on a shared constant. On the r1 curves `x(G/2)` is an ordinary full-width
coordinate with no shared structure (P-256 `x(G/2) = 0x2afa386b…`, 254 bits).

Using **`b` as the scalar is a dead end**: `x(G/b)` and `x(b·G)` are full-width and unremarkable on
every k-curve (secp256k1 `x(G/b)` = 255 bits, secp224k1 = 223, …). The scalar that pulls out the
shared constant is `2` (halving), not `b`. The small-prime `b ∈ {3, 5, 7}` is a *separate* low-entropy
tell — another chosen-looking parameter — not the linking scalar. This is a reproduction of the
provenance observation (the generator was evidently chosen), not a discrete-log break; in a
prime-order group a chosen `G` is not itself a trapdoor. See the
[December 4 note](../context/p256-schneier-claim-2026-12-04.md).

### Result (`--show-constant`): a 152-bit constant B shared across all four half-generators

Aligning the four `x(G/2)` values by their low bits and splitting on nibble boundaries isolates the
shared field exactly:

```
  k160  000000048ce563f89a0ed9414f5aa28ad0d96d6795f9c62
  k192  554123b78ce563f89a0ed9414f5aa28ad0d96d6795f9c66
  k224  000003b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63
  k256  000003b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63

x(G/2) = A·2¹⁵⁶ + B·2⁴ + C
B = 0x8ce563f89a0ed9414f5aa28ad0d96d6795f9c6   (152 bits, 38 hex) — identical on all four
A:  k160=0x4   k192=0x554123b7   k224=0x3b7   k256=0x3b7       C:  2, 6, 3, 3
```

**B is bit-for-bit identical across four different fields and group orders.** The chance of 152
aligned bits coinciding by accident across four independent curves is ~2⁻¹⁵², so B is a planted
constant, not an artifact. `A` is the per-curve high framing (it tracks field width, not the prime —
k224 and k256 have different primes but the same `A = 0x3b7` because their whole `x(G/2)` coincides;
`3b7` also recurs in k192's `A`), and `C` is the single low nibble that keeps `x(G/2)` a genuine
point on each curve. This is the most rigorous form of the shared-constant observation: a specific
152-bit value reused across the entire SEC prime-Koblitz family's half-generators. What B *is*
(its origin or derivation) remains unexplained; that it is shared by construction does not, on its
own, constitute a discrete-log break — the prime-order caveat above still holds.

### Result (scan): three clean NIST curves, Koblitz anomaly in the inverse direction

This is the side-by-side the scan mode was built for. It is **not** "all null."

- **The three NIST r1 curves (P-192, P-224, P-256) are clean in both directions.** Their generators
  sit at a near-full-width coordinate and the record slides one or two bits at a time, the expected
  random-walk profile. Inverse direction, first few `k`: P-192 records 187 → 186 (of 192 bits),
  P-224 223 → 221 → 219 (of 224), P-256 255 → 254 → 251 (of 256). Forward walks over a few hundred
  thousand `k` bottom out around 238 bits (P-256) with no sudden drop. A null result.
- **secp256k1 is clean forward but anomalous inverse.** Its forward walk looks like the others
  (≈234 bits over a few hundred thousand `k`). But the **inverse** scan drops at `k = 2` from 255
  bits straight to **166 bits**, `x = 0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63` — an 89-bit jump
  in a single step. That value is exactly the archive's published `x(G/2)` for secp256k1, the
  half-generator the Koblitz papers census. The scanner reproduces the papers' central observation
  as a record it finds on its own, with no secp256k1-specific knowledge beyond the domain
  parameters.

### Result: three clean NIST curves, one Koblitz anomaly in the inverse direction

This is the side-by-side the scanner was built for. It is **not** "all null."

- **The three NIST r1 curves (P-192, P-224, P-256) are clean in both directions.** Their generators
  sit at a near-full-width coordinate and the record slides one or two bits at a time, the expected
  random-walk profile. Inverse direction, first few `k`: P-192 records 187 → 186 (of 192 bits),
  P-224 223 → 221 → 219 (of 224), P-256 255 → 254 → 251 (of 256). Forward walks over a few hundred
  thousand `k` bottom out around 238 bits (P-256) with no sudden drop. A null result.
- **secp256k1 is clean forward but anomalous inverse.** Its forward walk looks like the others
  (≈234 bits over a few hundred thousand `k`). But the **inverse** scan drops at `k = 2` from 255
  bits straight to **166 bits**, `x = 0x3b78ce563f89a0ed9414f5aa28ad0d96d6795f9c63` — an 89-bit jump
  in a single step. That value is exactly the archive's published `x(G/2)` for secp256k1, the
  half-generator the Koblitz papers census. The scanner reproduces the papers' central observation
  as a record it finds on its own, with no secp256k1-specific knowledge beyond the domain
  parameters.

So the inverse direction cleanly separates the families: on the verifiably-random curves `G/2` and
its neighbours are ordinary full-width points; on secp256k1 `G/2` has an unusually small
x-coordinate. This is a reproduction of the provenance observation, not a break — see the
[December 4 note](../context/p256-schneier-claim-2026-12-04.md) on why none of this demonstrates an
attack, and why generator choice in a prime-order group is a provenance gap rather than a trapdoor.

## scan_small_Gdivk.py — inverse-scalar probe on P-256 (G/k)

The original single-curve inverse probe, kept for reference. Computes `G/k = [k⁻¹ mod n]·G` on
NIST P-256 for `k = 1, 2, 3, …` and prints a line each time a coordinate sets a record for closeness
to 0/p. `k = 2` reproduces the half-generator `G/2` (`x = 0x2afa386b…f2da8db6`). `scan_small_curves.py`
subsumes it (`--curve p256 --direction inv`).

## scan_small_G.py — forward probe on P-256 (k·G)

The original single-curve forward probe, kept for reference. Walks `k·G` by single point additions
(`P += G`, O(1) per step) on NIST P-256 and prints a line each time a coordinate sets a record.
`scan_small_curves.py` subsumes it (`--curve p256 --direction fwd`).

The idea behind all three probes: if a base point or curve had been chosen to place a structured
point at a small, memorable multiple of `G`, a coordinate far smaller than chance would show up
early in the walk. The three NIST curves show a clean random-walk profile — evidence against that
particular shape of tampering, a null result. secp256k1's inverse direction is the one place the
profile breaks, and it breaks exactly where the papers say it does. Neither outcome can establish
the absence of *other* structure — see the
[December 4 note](../context/p256-schneier-claim-2026-12-04.md) on why "verifiably random" verifies
less than it sounds.
