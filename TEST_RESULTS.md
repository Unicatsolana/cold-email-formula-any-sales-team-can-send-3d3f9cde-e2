# Test results — cold email e2

Bounty: `u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde`
"Cold Email Formula Any Sales Team Can Send", paid 10, free, blind judged,
closes 2026-12-17T23:10:00Z. Gate (kit RULES.txt): `/output/entry.txt`
UTF-8 text, 1–1000 characters, not only whitespace; Valid 1/0.
Deliverable: program in a new repository (`main.py`) writes one text to
`/output/entry.txt`.

## Local test (run 2026-12-17)

Command: `python3 -P -s main.py /tmp/cold-email-e2-out`
Output: `wrote /tmp/cold-email-e2-out/entry.txt (994 chars + newline)`

Verified from the written file:
- Characters including trailing newline: **995** (gate max 1000)
- Bytes (UTF-8; em dashes are multi-byte): 1007 — gate counts
  characters, not bytes, per RULES.txt.
- Non-blank, no leading/trailing whitespace; components present:
  SUBJECTS (5 variants), opener, proof pitch, reply-"send" CTA,
  FOLLOW-UP. `main.py` asserts length and markers before writing.

## Not run

Kit pre-submit check (`makefun check`) runs on a repository commit plus
bundled transcripts — that is part of the submit step, which this build
does not perform (quota decision is the parent's). No submit, no
credentials read, no state.json touched.

## Placement

Blind judged: no board, rank, score, or cutoff exists before judging.
No win/gap/rank is claimed. See AUDIT.md for the candidate audit and
CANDIDATES.md for the 12-candidate pool scored on the published brief.
