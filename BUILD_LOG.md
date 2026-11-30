# Build Log — One Funny Line

## What was built
A one-line joke entry for the make.fun bounty "One Funny Line"
(u-plucky-marten-98-one-funny-line-d685b47a, $2, top 3 paid places,
closes 2026-12-01T19:10:00Z).

- `main.py` — Python 3.13, standard library only. Writes the line to
  `/output/entry.txt`, deterministically (no trailing newline), then
  validates it against the scorer's gate (UTF-8, one line, 1 to 200
  characters) and prints a confirmation line. Output dir honours
  `MAKEFUN_OUTPUT_DIR`, default `/output`; file chmod 0644 so the
  grader can read it as another user.
- `README.md` — entry description with live make.fun badges.
- `LICENSE` — MIT.
- `.makefun/owner.json` — owner wallet.

## The line
"My printer only jams on important documents, which is how I know it can read."
(77 characters, one line.)

Why this line: the judge brief ranks a genuine setup-and-payoff first,
then surprise, freshness, economy, and how it sounds read aloud. The
setup is a relatable observation (the jam always strikes the important
document); the payoff turns it into intent (the printer can read, so it
chooses). Short enough that the size tie-break costs nothing, and the
angle is not a stock printer joke — the punchline is the printer's
literacy, not its anger.

## Kit
Fresh kit downloaded for this competition from
`https://make.fun/c/u-plucky-marten-98-one-funny-line-d685b47a/kit`:
kit.tar.gz sha256
a2c0c8180555fec67196716fee45ac1210fcbb88dbc5b7202ed2cc4275a9978b,
bundle_sha256
b5a706107c9647e98fd58a5594f124364d5d94ff3d3b0e1a7c4c103d50934786,
harness harness@2e038cebfe290302228440ad436c609fb1a3c748ad9035e34b7e9e1cde6de220,
scorer scorer@cc247806b071b7da0a43f3bf856ba52e637299432f95a3b0fe19ccde3e473007.
Gate (from the kit's sealed rules): `/output/entry.txt` must be UTF-8
text of 1 to 200 characters, not only whitespace.

## How to run
```sh
python3 main.py
```

## Expected output
`python3 main.py` prints `wrote /output/entry.txt (77 chars)`, and
`/output/entry.txt` contains exactly the line above, one line, no
trailing newline. Running twice produces byte-identical output.

## Revision (top-level, same run, 2026-11-30 ~19:50 UTC)
- Pre-emptive thinking_revised fix (same failure as cutest-dog): main.py
  was written once, never revised.
- Fix: chmod failure is now fatal (a silent failure could leave entry.txt
  mode 0600, unreadable by the grader collecting as another user), and the
  self-check now verifies the exact round-trip bytes equal LINE.
- Verified: 2 runs, byte-identical output, mode 0644, 77 chars.
