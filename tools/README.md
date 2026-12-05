# tools

Small, self-contained scripts that accompany the papers. Each is a probe you can re-run, not a
dependency of anything else in the archive.

The probes all scan the same "unusually small coordinate" question along a generator's orbit, in
two directions:

- **inverse** `G/k = [k⁻¹ mod n]·G` — the direction the generator-provenance question needs. It asks
  whether `G` is a small, round multiple *of* some structured point, i.e. whether a structured point
  `H` exists with `G = k·H` for small `k` (equivalently `H = G/k`). This is the primary scan.
- **forward** `k·G` — asks whether a small multiple of `G` lands on a structured point.

## scan_small_curves.py — all four curves, both directions

The general scanner. A per-curve table holds the domain parameters for **P-192**, **P-224**,
**P-256** (the verifiably-random NIST r1 curves, `a = −3`) and **secp256k1** (the Koblitz curve,
`a = 0`, `b = 7`), so the families can be compared side by side. Each field prime is written
arithmetically rather than as a bare hex literal (e.g. `p256 = 2**256 − 2**224 + 2**192 + 2**96 − 1`,
`k1 = 2**256 − 2**32 − 977`).

**Startup self-check.** Before any scan, every curve's generator is checked against the curve
equation `y² ≡ x³ + a·x + b (mod p)`. A failure aborts with a message rather than scanning bad
constants. All four shipped curves pass:

```
self-check: generator on curve y^2 == x^3 + a*x + b (mod p)
   p192  PASS   p224  PASS   p256  PASS   k1  PASS
```

For `k = 1, 2, 3, …` the scanner watches for a point whose x- or y-coordinate is *unusually small* —
close to 0 or to `p`, in the signed sense `min(v, p − v)` — and prints a line each time the record
improves. The inverse direction is a full scalar multiply per `k`; the forward direction is a single
point addition per `k` (`P += G`), so it covers far more `k` per second.

### Usage

```sh
python3 scan_small_curves.py                                   # all four curves, G/k, 10s each
python3 scan_small_curves.py --curve k1 --direction inv        # one curve, inverse only
python3 scan_small_curves.py --curve p256 --direction both     # both directions
python3 scan_small_curves.py --direction fwd --seconds 60      # forward walk, time budget
python3 scan_small_curves.py --max 5000000                     # stop after this many k
python3 scan_small_curves.py --target-bits 200                 # stop early within 200 bits of 0/p
```

`--curve` takes `p192｜p224｜p256｜k1｜all` (default `all`); `--direction` takes `inv｜fwd｜both`
(default `inv`). Each record line is `k`, which coordinate (`x`/`y`), how many bits it sits from 0/p,
and that signed distance in hex. Pure Python, standard library only.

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
