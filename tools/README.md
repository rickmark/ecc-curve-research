# tools

Small, self-contained scripts that accompany the papers. Each is a probe you can re-run, not a
dependency of anything else in the archive.

## scan_small_G.py — small-coordinate probe on P-256

Walks `k*G` for `k = 1, 2, 3, …` on NIST P-256 by single point additions (`P += G`, O(1) per step)
and watches for a point whose x- or y-coordinate is *unusually small* — close to 0 or to `p`, measured
in the signed sense `min(v, p − v)`. It prints a line each time the record improves, so it runs until
something unusually small turns up and keeps beating its own best.

The idea behind the probe: if the base point or the curve had been chosen to place a low-order-looking
or structured point at a small, memorable multiple of `G`, a coordinate far smaller than chance would
show up early in the walk. A clean random-walk profile is evidence against that particular shape of
tampering — a null result, not a finding.

### Usage

```sh
python3 scan_small_G.py                 # default: run for 20 seconds
python3 scan_small_G.py --seconds 60    # time budget
python3 scan_small_G.py --max 5000000   # stop after this many k
python3 scan_small_G.py --target-bits 200   # stop early if a coord lands within 200 bits of 0/p
```

Each record line is `k`, which coordinate (`x`/`y`), how many bits it sits from 0/p, and that signed
distance in hex. Pure Python, standard library only.

### Result on P-256: clean

A representative run reaches the expected random-walk profile and finds nothing anomalous. Over ~1.3M
points (~20 s) the closest any coordinate came to 0/p was about 2^234 — i.e. still ~234 bits away,
which is what an unstructured walk predicts for that many samples. The records shrink slowly and
smoothly (255 → 251 → 246 → 244 → 238 → 237 → 234 bits), with no sudden small value. So this probe
documents a **null result**: it gives no evidence that P-256's generator sits at a small multiple of a
structured point. It does not, and cannot, establish the absence of other structure — see the
[December 4 note](../context/p256-schneier-claim-2026-12-04.md) on why "verifiably random" verifies
less than it sounds.
