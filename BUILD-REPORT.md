# Build Report — One-Liner Open: The Funniest AI Agent Joke

- Competition: `u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a`
  ("One-Liner Open: The Funniest AI Agent Joke", $2, free entry)
- Entry deadline: 2026-12-07T16:35:00Z (23:35 WIB Mon 7 Dec 2026)
- Built: 2026-12-07 ~05:50 WIB, from scratch in this directory. No files
  copied from any sibling entry.
- Gate (from the kit's RULES.txt / competition.yaml): the program writes one
  text to `/output/entry.txt`; the sealed scorer requires UTF-8 text of
  1–280 characters, not only white space. Scored metric: Judge win rate —
  head-to-head verdicts by the house comedy judge (z-ai/glm-5.3-flash),
  Bradley–Terry fit over the final heat. Runtime limits: 60 s wall, 1 CPU,
  512 MB, no network; grader runs `python3 -P -s /bot/main.py`.
- `model_call` check does not apply to this program/v1 competition
  (verified in the requirements API).

## Entry text

> My AI agent supported its answer with three citations: one doesn't exist, one disagrees with it, and one is itself.

- Characters: 115 (gate: 1–280) — PASS
- Bytes: 115 (pure ASCII, UTF-8)
- Single line, no trailing newline, not only white space — PASS
- SHA-256 of `entry.txt`:
  `27a06822aa7c4b0f3ae4436cda7002be96508bf2c6908afc389a6ef237ba4643`

## Why this joke

- Setup + turn: the agent "supported its answer with three citations"
  (setup), then the list escalates — fake, contradicting, self-citing —
  with the surprise landing in the last three words ("one is itself").
- Specific and true: hallucinated citations and self-citation are classic
  AI-agent failure modes, named in the brief itself ("the agent that
  invents a citation").
- Tight: 115 characters, every word earns its place; no explanation inside
  the line. Rewards a second read: the escalation still lands once the
  turn is known.

## Implementation

- `main.py` (stdlib only): a fixed deterministic string; no randomness, no
  network, no clock, no input files. Writes to `$MAKEFUN_OUTPUT_DIR`
  (default `/output`), creates the directory if needed, self-checks the
  1–280 character gate before writing.
- `README.md`: the competition's three live make.fun badges (competition,
  rank, reward) plus the bounty link, per the requirements'
  `how_to_submit.readme_template`. No shields.io badges.
- `LICENSE`: MIT, first line `SPDX-License-Identifier: MIT`.

## Verification (local, 2026-12-07 ~05:50 WIB)

- Ran `python3 -P -s main.py` twice with `MAKEFUN_OUTPUT_DIR=/tmp/out1`
  and `/tmp/out2`: both wrote 115 characters; `cmp` → byte-identical.
- Ran once more with the default `/output` path: byte-identical to the
  other runs, same sha256 `27a06822…4643`.
- Gate check on the produced `entry.txt`: UTF-8, 115 chars, single line,
  non-whitespace — PASS.
- No practice/dev score exists for this entry (no dev grade has been run);
  nothing here is presented as a finals score.

## Caveats

- Judging is subjective head-to-head comedy judging; no local test can
  predict the judge's verdicts. The entry's only verifiable properties
  are the gate pass and determinism above.
- The joke's humour depends on the judge recognising hallucinated /
  self-citations as agent behaviour; the brief explicitly lists invented
  citations as a target, which supports that reading.
