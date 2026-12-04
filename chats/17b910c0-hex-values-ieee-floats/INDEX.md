# Extraction index: Interpreting hex values as IEEE floats

Source chat uuid: 17b910c0-1677-46b7-bd6b-7f8ff2eeba10 (claude.ai, 2026-11-12 07:49 to 20:03 UTC), 29 messages.
Recovered 2026-12-04 by reading the conversation JSON through the browser (automatic download was blocked), then transcribing the tool inputs. The prose transcript is already in `transcripts/hex-values-ieee-floats.txt`.

Tool inputs (all `bash_tool` calls that wrote and ran a Python script in /tmp):

| File | Message | What it tests |
| --- | --- | --- |
| tool-inputs/msg003-t.py | 3 | Verifies 2·(G/2) = G on all four curves; last-nibble on-curve table; IEEE double decodings at every byte offset |
| tool-inputs/msg007-t2.py | 7 | "secp256k1 first, carry the value over" hypothesis; truncations of V for secp160k1; prefix variants |
| tool-inputs/msg011-t3.py | 11 | Integer roots, leading-digit match against root constants, roots and residues in the field |
| tool-inputs/msg013-decimal.py | 13 | Decimal forms of the three distinct x(G/2) values |
| tool-inputs/msg017-t4.py | 17 | Binary view; GF(2)[x] factorisations of prefixes and values; gcds |
| tool-inputs/msg017-t5.py | 17 | Carryless division of the secp256k1 value by 0x3b7; random baseline (1 in 512) |
| tool-inputs/msg019-t6.py | 19 | Leading-slice moduli at every shift for all values; 0.7 percent random baseline |
| tool-inputs/msg021-t7.py | 21 | Whether (x+1)^3 and the ninth cyclotomic factor divide the other two values for any final digit |
| tool-inputs/msg023-t8.py | 23 | Whether the trailing digit or offset B is a remainder mod 7 (or mod 5 to 16) of a natural quantity; random baseline |

Other tool calls in the chat: one `memory_read`, one `view` of the Docs skill, one `Artifact list`, four `Claude Docs:read`, and two `Claude Docs:update` calls that inserted Finding 6 (message 5) and Findings 7 to 9 (message 25) into the Addendum doc. Those sections are present in `artifacts/Addendum Computational Checks on the SEC 2 Koblitz Residues.md`, so the doc edits are not duplicated here.

Scripts need Python 3 with sympy and mpmath where imported. They were run in Claude's sandbox; outputs are quoted in the transcript.
