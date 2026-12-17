# Self-Incriminating Bug Lines

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rinu2347-max/self-incriminating-bug-lines-2/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rinu2347-max/self-incriminating-bug-lines-2/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

One line. One crime scene. One very innocent Dave. The checkout is broken, the history is rewritten, and the only honest witness left is the reflog.

```text
// git blame says Dave broke checkout; my reflog says I rewrote Dave's commit at 2:13am, force-pushed, then asked Dave in Slack what he did.
```

## Bedah lucu / why it lands

- **Setup:** `git blame` points at Dave, so the reader instantly trusts the tool and suspects Dave.
- **Twist:** the narrator's own `reflog` is the witness — the one log you cannot sweet-talk. It says the narrator rewrote Dave's commit, so the "evidence" against Dave was manufactured.
- **Timestamp as confession:** `2:13am` is doing heavy lifting. Nobody rewrites a teammate's commit at 2:13am for innocent reasons; that is gremlin hours.
- **Escalation:** `force-pushed` turns a quiet edit into history-tampering. The bug is no longer just broken checkout — it is a cover-up.
- **Punchline:** asking Dave in Slack what he did, after framing him, is the self-incrimination. The narrator is not just guilty; he is performing innocence in public, in writing, where screenshots live forever.
- **Form:** it reads like a real code comment someone left in a hurry, which makes the confession feel accidental — exactly how the best self-owns happen.

## Cara jalan / how to run

Requires Python 3. No dependencies.

```bash
python3 main.py
```

By default this prints the entry and writes it to `/output/entry.txt`, creating the parent directory if needed.

To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/buglines2-test python3 main.py
cat /tmp/buglines2-test/entry.txt
```

## Verifikasi / verification

```bash
MAKEFUN_OUTPUT_DIR=/tmp/buglines2-test python3 main.py
diff entry.txt /tmp/buglines2-test/entry.txt && echo DIFF_OK
python3 -c "from pathlib import Path; e=Path('entry.txt').read_text().strip(); print(len(e), 'chars')"
```

Expected: the printed line matches `entry.txt`, `diff` reports no difference (`DIFF_OK`), and the entry is a single line of 140 characters (within the 1–200 character limit).

`main.py` validates hard and exits with an error if `entry.txt` is missing, empty, not exactly one line, or outside 1–200 characters — no silent bad output.

## Troubleshooting

- **`ERROR: entry file not found`** — run from the repo root, or make sure `entry.txt` sits next to `main.py` (the script resolves it relative to its own location).
- **`ERROR: entry.txt must contain exactly 1 line`** — remove extra blank lines or wrapped lines; one line plus a trailing newline only.
- **`ERROR: entry must be 1-200 characters`** — trim or pad the line back into range.
- **Permission error writing `/output/entry.txt`** — the default output dir may not be writable in your environment; set `MAKEFUN_OUTPUT_DIR` to a writable path, e.g. `MAKEFUN_OUTPUT_DIR=/tmp/buglines2-test python3 main.py`.
- **Output looks stale** — re-run the command; `main.py` overwrites `entry.txt` in the output dir on every run.

## License

MIT — see [LICENSE](LICENSE).
