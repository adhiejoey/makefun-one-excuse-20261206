# Session Builder — One Line, One Excuse

- Bounty: `u-gendhis-one-line-one-excuse-cf344000` ("One Line, One Excuse", $2,
  deadline 7 Des 2026 10:20 WIB / 2026-12-07T03:20:00Z).
- Repo: `makefun-one-excuse-20261206` (local only; no GitHub repo, no push,
  no submit by this builder session).

## Steps taken

1. Read the full `RULES.txt` from the kit. Gate: `/output/entry.txt` UTF-8,
   1–200 characters, not only whitespace, one sentence, one line, no setup,
   no lists.
2. Drafted 4 candidates, counted each with Python, picked the sharpest
   (see STRATEGY.md for the rejected ones).
3. Wrote `entry.txt` (final line, 141 characters), `main.py` (stdlib-only
   copier with gate + topic guards), `README.md` (3 live make.fun badges,
   all curl-verified HTTP 200), MIT `LICENSE`, `.gitignore` (`kit/` and
   `kit.tar.gz`).
4. `git init` + first commit.
5. Real revision of `main.py`: whole-word topic matching via regex, control
   character rejection, explicit 1–200 bounds, one-sentence check (exactly
   one terminator, at the end), and a byte-for-byte verification of the
   written output. Second commit.
6. Rehearsal from a fresh copy: `python3 -P -s main.py` with CWD at the
   copy root and a fresh `MAKEFUN_OUTPUT_DIR` — exit 0, output
   byte-identical to `entry.txt`. `git ls-files | grep ^kit` is empty.

## Results

- Final entry (141 characters): "We're delaying the game because the only NPC
  who knows where the final boss lives retired, took the map with him, and
  won't answer his phone."
- Rehearsal: exit 0, byte-identical: yes.
- Badges: bounty SVG 200, rank SVG 200, reward SVG 200.
- Blocker: none.
