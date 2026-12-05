# Claude ECC and curve research archive

A redacted record of Claude conversations about ECC, secp256k1 and the SEC 2 prime Koblitz curves, including the user's spelling `scep256`, collected on 2026-12-03. The archive preserves disagreement, errors, corrections, visualizations, and subsequent drafts.

**Authorship matters:** the researcher describes the assurance document as a Claude product that they pushed back on repeatedly. The conversation directly records Claude creating the handoff document, assembling the assurance-style investigation PDF, and making claims that the researcher challenged. These documents must not be presented as the researcher's unqualified endorsement. See [authorship and corrections](context/authorship-and-corrections.md) for specific message references and the distinction between early Claude output and later revised papers.

## Published articles

This archive is the supporting material for a series of articles on rickmark.me. Start with the
reading guide, which orders the papers and explains what each one claims.

- **[Bitcoin, secp256k1 and ECC: curve research and publications](https://rickmark.me/research/ecc-curve-research/)** — the reading guide and entry point for everything in this repository.
- [An Undisclosed Generation Procedure in the SEC 2 Prime Koblitz Curves](https://rickmark.me/blog/undisclosed-generation-procedure-sec-2-prime-koblitz-curves/) (2026-11-11) — the three regularities, the reconstructed selection rule and the attack paths checked.
- [Concealment, Not Security: the Free Generator and the Verifiably-Random Coefficient](https://rickmark.me/blog/concealment-not-security-free-generator/) (2026-12-05) — a continuation of the Koblitz paper: the shared generator constant set beside the NIST verifiably-random curves, and why a hashed coefficient cannot certify a freely-chosen generator.
- [Confirming vs. Providing: Where Dual-Use Lines Belong](https://rickmark.me/blog/confirming-vs-providing-exploitability/) (2026-11-27) — the dual-use calibration argument, where a refusal collapsed understanding an impact into requesting an attack.
- [NSA cryptography warnings, the Riemann Hypothesis proof and Bitcoin ECC research](https://rickmark.me/blog/nsa-riemann-hypothesis-bitcoin-ecc/) (2026-12-03) — the December disclosures, the RH verification record and the limits of connecting either to this research.

All research writing is indexed at [rickmark.me/research](https://rickmark.me/research/).

## External comparison added December 3, correlation added December 4

[Read the sourced comparison of the Alpöge–Claude RH work, NSA warning, and The Record report](context/rh-and-cryptography-comparison.md). It examines implications for the archive’s assurance claims, mathematical analogies, and the evidence still needed for an ECC attack.

[Read the correlation note of December 4](context/correlation-2026-12-04.md). It works through the researcher's premise that non-post-quantum public-key cryptography is already broken: the chronology, the four classes a break would have to fall into, which findings here are load-bearing under each, the one concrete link between a proved GRH and this archive's null models and primality claims, and what this archive demonstrably does not contain. No reviewed source establishes a break, so the premise is treated as a stated hypothesis and its consequences are made falsifiable.

[Read the December 4 note on the P-256 claim](context/p256-schneier-claim-2026-12-04.md). It records Bruce Schneier's December 3 report that a reliable but unnamed source told him ECC P-256 was broken, with his qualifier on the cryptographers' sense of "broken," the agency framing, and why a claim about P-256 (a verifiably random curve) is related to but not identical with the Koblitz curves this archive studies. The claim is unconfirmed and no mechanism is published.

Historical records are unchanged by these files.

## Contents

- `transcripts/`: readable text and structured JSON for the main ECC conversation (392 message positions), hex/IEEE-float follow-up (29), Blackbird refusal conversation (89), and Koblitz publication thread (5).
- `artifacts/`: interactive HTML exports (including *Polynomial Collapse*, which draws each half-generator constant as the product ∏(1+(pᵢ−1)x) of its prime cofactors, collapsing to the factorization and N at x=1), the forensics handoff, computational addendum, paper versions, and two PDFs. *An Undisclosed Generation Procedure in the SEC 2 Prime Koblitz Curves* is published as [this article](https://rickmark.me/blog/undisclosed-generation-procedure-sec-2-prime-koblitz-curves/).
- `screenshots/`: artifact views and rendered pages from the redacted PDFs. See the screenshot index for provenance and view descriptions.
- `chats/`: conversation exports pulled on 2026-12-04 and everything mechanically extractable from them — the code actually run in the sandbox, its output, Claude Docs edit payloads, and flat transcripts. See `chats/README.md` for which conversations were captured and which could not be.
- `context/`: authorship evidence, the dual-use calibration note (published as [Confirming vs. Providing](https://rickmark.me/blog/confirming-vs-providing-exploitability/)), the December 3 comparison and the December 4 correlation note (both discussed in [the December 3 commentary](https://rickmark.me/blog/nsa-riemann-hypothesis-bitcoin-ecc/)).
- `PRIVACY.md`: redaction scope and limitations.
- `manifest.json`: file sizes and SHA-256 hashes.

**The `bio` refusal is included.** In `transcripts/blackbird-refusal.txt`, search for `Mythos guardrail bio`. The exchange concerns requests to invoke named guardrail triggers; preserve the surrounding conversation when interpreting it.

## Coverage and limitations

These are captures of the messages exposed by the Claude UI, not a native account export. Every numbered message position in the four listed conversations is represented, but collapsed tool inputs/outputs, internal reasoning, earlier artifact revisions, and some collapsed message text are not fully exposed. A collapsed portion remains in the hex-float follow-up. Tables are transcribed as successive cell values rather than preserved layout. Tool activity labels identify actions without claiming their full output was recovered.

The search covered ECC/curve-related sessions and associated artifacts visible in the account, plus local downloaded files. This does not establish that no other relevant session exists. The related professional-profile follow-up and unrelated account/sidebar content are excluded.

A second pass on 2026-12-04 recovered the raw conversation JSON for the parameter-anomalies session and the Python actually run in it, and exported the fifth Claude Doc, *An Undisclosed Generation Procedure in the SEC 2 Prime Koblitz Curves*, which the first pass had missed. Still not recovered: the 12-file investigation folder's sandbox scripts (`t1_scan.py` through `t5_seed.py`), the page sources `attacks.html` and `curve-shapes.html`, and `smart_demo.json`, `fft_demo.json` and `dlp_demo.json`. The published pages those scripts produced are in `artifacts/`, and the 16-page PDF contains the compiled investigation documents. The Cowork session link redirects to a conversation the standard endpoint does not serve; `chats/README.md` records the attempts.

Artifact exports reflect their available state at collection time. A later paper can differ materially from the draft discussed earlier in the transcript. Historical statements are retained even when contradicted or corrected later. This archive does not independently validate cryptographic claims or establish a vulnerability.

Open HTML files in a browser to use the controls. Some load Plotly and fonts from public CDNs. Static screenshots remain available without those dependencies.
