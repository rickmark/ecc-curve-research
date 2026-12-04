# Claude ECC and curve research archive

A redacted record of Claude conversations about ECC, secp256k1 and the SEC 2 prime Koblitz curves, including the user's spelling `scep256`, collected on 2026-12-03. The archive preserves disagreement, errors, corrections, visualizations, and subsequent drafts.

**Authorship matters:** the researcher describes the assurance document as a Claude product that they pushed back on repeatedly. The conversation directly records Claude creating the handoff document, assembling the assurance-style investigation PDF, and making claims that the researcher challenged. These documents must not be presented as the researcher's unqualified endorsement. See [authorship and corrections](context/authorship-and-corrections.md) for specific message references and the distinction between early Claude output and later revised papers.

## External comparison added December 3

[Read the sourced comparison of the Alpöge–Claude RH work, NSA warning, and The Record report](context/rh-and-cryptography-comparison.md). It examines implications for the archive’s assurance claims, mathematical analogies, and the evidence still needed for an ECC attack. Historical records are unchanged.

## Contents

- `transcripts/`: readable text and structured JSON for the main ECC conversation (392 message positions), hex/IEEE-float follow-up (29), Blackbird refusal conversation (89), and Koblitz publication thread (5).
- `artifacts/`: five interactive HTML exports, the forensics handoff, computational addendum, paper versions, and two PDFs.
- `screenshots/`: artifact views and rendered pages from the redacted PDFs. See the screenshot index for provenance and view descriptions.
- `context/`: authorship evidence and the related dual-use calibration note.
- `PRIVACY.md`: redaction scope and limitations.
- `manifest.json`: file sizes and SHA-256 hashes.

**The `bio` refusal is included.** In `transcripts/blackbird-refusal.txt`, search for `Mythos guardrail bio`. The exchange concerns requests to invoke named guardrail triggers; preserve the surrounding conversation when interpreting it.

## Coverage and limitations

These are captures of the messages exposed by the Claude UI, not a native account export. Every numbered message position in the four listed conversations is represented, but collapsed tool inputs/outputs, internal reasoning, earlier artifact revisions, and some collapsed message text are not fully exposed. A collapsed portion remains in the hex-float follow-up. Tables are transcribed as successive cell values rather than preserved layout. Tool activity labels identify actions without claiming their full output was recovered.

The search covered ECC/curve-related sessions and associated artifacts visible in the account, plus local downloaded files. This does not establish that no other relevant session exists. The original 12-file investigation folder, scripts and JSON results mentioned by Claude were not recovered as separate downloads; the available 16-page PDF contains the compiled investigation documents. The related professional-profile follow-up and unrelated account/sidebar content are excluded.

Artifact exports reflect their available state at collection time. A later paper can differ materially from the draft discussed earlier in the transcript. Historical statements are retained even when contradicted or corrected later. This archive does not independently validate cryptographic claims or establish a vulnerability.

Open HTML files in a browser to use the controls. Some load Plotly and fonts from public CDNs. Static screenshots remain available without those dependencies.
