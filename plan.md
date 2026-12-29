# Execution Plan: `entry-song-repeat`

- **Bounty:** `u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63` — *The Song on Repeat in Your Headphones the Longest* (`program/v1`, `$2.50` Solana escrow split across top 10 places: `$0.78` down to `$0.03`)
- **Entry repo (`branch: entry-song`, base commit `1f7ea37`):** `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat`
- **Kit (read-only):** `/home/mika/workspace/vivlos/misc/makefun/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63-kit`
- **Reference pattern (read-only, never edit or copy byte-for-byte):** `/home/mika/workspace/vivlos/misc/makefun/entry-umbrella-sentence`

---

## 1. Objective, Judging Criteria, Gate & Deadline

### Objective
Build a compact, stdlib-only Python 3.13 program (`/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/main.py`, target `1500–2000` bytes, strictly `< 2000` bytes) that validates and writes the locked single-line text as raw UTF-8 bytes (**no trailing newline**) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt` when the env var is unset.

**Locked entry text (immutable — do not modify any character or quote):**
```text
Lord Huron's 'The Night We Met', the line 'I had all and then most of you, some and now none of you', on the 11:40 train home the winter I moved out.
```
- **Length:** `149` characters, `149` UTF-8 bytes, single line, no `\n` or `\r`.
- **SHA-256:** `d7e719c158c71d1724532fd4286a7d613ec3330cf8360f9243e2d1a72758517c`

### Sealed Gate
- `/output/entry.txt` must be UTF-8 text of `1` to `200` characters, not only white space.
- The sealed scorer emits `Valid` (`1` or `0`); invalid entries receive no rate and no prize.
- Our `149`-character single line leaves `51` characters of margin below `200` and omits any trailing newline (which also preserves the smaller-bytes `Size` tie-breaker).

### Judge Brief (verbatim from `RULES.txt`)
> "Each entry is one line naming a real, specific song kept on repeat in headphones the longest, plus the concrete replay detail that makes it the entrant's own."

Weigh entries on these criteria, most important first:
1. "A real, specific song kept on repeat in headphones the longest, with a concrete replay detail (a lyric, a second, a place, a season) and not vague praise or a bare famous title; anything missing that loses to any entry on the subject."
2. "A concrete detail only a repeat listener would know, so the line makes you hear the song and feel why it never left the loop."
3. "Instantly relatable to anyone who has looped a song for weeks."
4. "An honest, unadorned voice, with no review-speak and no hype."
5. "Compact and clean: one line, within 200 characters."

> "Vague praise and a famous title without a detail are not rewarded. Length for its own sake does not count."

### Blind Rounds, Deadline & Transcript Gate
- **Competition window:** Opened `2026-12-27T09:00:06Z`; final deadline `2026-12-29T09:00:00Z`.
- **Blind rounds:** `3` rounds total; the 3rd round is the final at `2026-12-29T09:00:00Z`. Rule is `Force_Last` (max `5` submissions per UTC day): the latest valid submission received before the deadline counts unless an earlier finished submission is pinned via `makefun final`.
- **Transcript gate (headless `agy` execution):**
  - `thinking_reproduces >= 30%` of counted lines (`>= 1` authored line in `main.py`)
  - `thinking_turns >= 5` assistant turns containing text/thinking
  - `thinking_revised >= 2` separate assistant write/edit messages producing the final `main.py`
  - `thinking_on_task`, `thinking_own_work`, `thinking_in_window`, and `transcripts_run_record` all passing

---

## 2. Files to Create/Edit & Protected Boundaries

### Files to Create / Edit
- `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/plan.md` — written in this planning turn only.
- `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/main.py` — authored freshly and revised across at least `2` separate assistant write/edit messages during execution.

### Files and Directories Never to Touch
- Kit directory (read-only): `/home/mika/workspace/vivlos/misc/makefun/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63-kit`
- Earlier reference repo (read-only, never edit or copy byte-for-byte): `/home/mika/workspace/vivlos/misc/makefun/entry-umbrella-sentence`
- Scaffold committed at `1f7ea37` on branch `entry-song`:
  - `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/LICENSE`
  - `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/.makefun/owner.json`
  - `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/README.md` (preserve all three live make.fun badges verbatim)
  - `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/.gitignore`

### Never Commit
- `out/`, `*.tar.gz`, `*.log`, `*.tmp`, `.DS_Store`, local logs, or transcript archives.

---

## 3. Programme Design (`main.py`)

- **Runtime & footprint:** Python 3.13 standard library only (`hashlib`, `os`, `pathlib`, `sys`), `~1500–2000` bytes (strictly `< 2000` bytes). Zero third-party packages and zero sibling module imports so it runs cleanly under the grader's exact invocation `python3 -P -s /bot/main.py` (`-P` excludes the script directory from `sys.path`; `-s` excludes user site-packages; sandbox caps: `1` CPU, `512 MB` RAM, `64` PIDs, `60 s` wall clock, no network).
- **Constants:** Define the immutable 149-character entry text, `MIN_LEN = 1`, `MAX_LEN = 200`, `EXPECTED_LEN = 149`, and `EXPECTED_SHA256 = "d7e719c158c71d1724532fd4286a7d613ec3330cf8360f9243e2d1a72758517c"`.
- **Output path resolution:** Read `os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()`. If non-empty, resolve `Path(env_dir) / "entry.txt"`; otherwise resolve `Path("/output/entry.txt")`. Ensure the parent directory exists via `mkdir(parents=True, exist_ok=True)`.
- **Pre-write assertions:**
  1. Single-line gate: `text` is non-empty, `text.strip() == text` (no leading/trailing whitespace and not whitespace-only), contains neither `"\n"` nor `"\r"`, `len(text.splitlines()) == 1`, and `1 <= len(text) <= 200`.
  2. Binary digest check: strict `text.encode("utf-8")` has length `149`, does not end with `b"\n"` or `b"\r"`, and has SHA-256 equal to `EXPECTED_SHA256`.
- **Raw write & post-write verification:**
  1. Write exact bytes with `dest.write_bytes(payload)` (never `print()` or text-mode `write()` that could insert `\n`).
  2. Re-read `disk = dest.read_bytes()` and verify `disk == payload`, exact length `149`, exact SHA-256, no trailing newline, and strict UTF-8 decode still passing the `1..200` single-line gate.
- **Confirmation & exit codes:** On success, write one concise confirmation line to `sys.stderr` (path, byte length, SHA-256) and exit `0`. On `(OSError, ValueError, UnicodeError)`, write one concise error line to `sys.stderr` and exit `1`.
- **Revision workflow:** Create `main.py` in one assistant message, then refine it in at least one subsequent assistant edit message (e.g., tightening validation helpers or error reporting) so `thinking_revised >= 2` is guaranteed alongside `>= 5` assistant text turns. Author `main.py` freshly without copying `entry-umbrella-sentence/main.py`.

---

## 4. Ordered Runnable Steps

1. **Write and revise `main.py`** at `/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat/main.py` across `>= 2` separate assistant messages (`1` write + `>= 1` edit), keeping `wc -c main.py < 2000`.
2. **Execute locally under grader flags:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-song-repeat
   MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
   ```
3. **Verify byte length, SHA-256, gate compliance, and `main.py` size:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-song-repeat
   wc -c out/entry.txt main.py
   sha256sum out/entry.txt
   python3 -c 'import hashlib; from pathlib import Path; b=Path("out/entry.txt").read_bytes(); s=b.decode("utf-8"); assert 1<=len(s)<=200 and s.strip()==s and "\n" not in s and "\r" not in s and len(b)==149 and hashlib.sha256(b).hexdigest()=="d7e719c158c71d1724532fd4286a7d613ec3330cf8360f9243e2d1a72758517c"; print("valid")'
   ```
4. **Confirm protected scaffold files are untouched, commit `plan.md` and `main.py` (`out/` remains untracked), and check git status:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-song-repeat
   git diff 1f7ea37 -- LICENSE README.md .makefun/owner.json .gitignore
   git add plan.md main.py
   git commit -m "feat: add repeat-song entrypoint"
   git status --short
   ```
5. **Run kit transcript dry-run, bundle build (outside the repo), and pre-submit check:**
   ```sh
   KIT=/home/mika/workspace/vivlos/misc/makefun/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63-kit
   REPO=/home/mika/workspace/vivlos/misc/makefun/entry-song-repeat
   BUNDLE=/home/mika/workspace/vivlos/misc/makefun/song-repeat-transcripts.tar.gz

   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE" --dry-run
   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE"
   node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"
   ```
   *(Add any run-record or personal-detail flags reported by `--dry-run`, such as `--effort`, `--provider`, `--model`, `--mcp`, `--instructions`, or `--redact`.)*

---

## 5. Definition of Done

| Check | Command | Required Result |
| --- | --- | --- |
| Grader-flag run | `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` | Exit `0`; single concise confirmation line on `stderr` |
| Exact output size | `wc -c out/entry.txt` | `149 out/entry.txt` |
| Exact SHA-256 | `sha256sum out/entry.txt` | `d7e719c158c71d1724532fd4286a7d613ec3330cf8360f9243e2d1a72758517c  out/entry.txt` |
| Gate invariant | `python3 -c '...print("valid")'` (Step 3) | Prints `valid` and exits `0` |
| Entrypoint size | `wc -c main.py` | `< 2000` bytes (target `1500–2000`) |
| Clean git tree | `git status --short` | Empty (`out/` ignored; `1f7ea37` scaffold untouched) |
| Kit pre-submit check | `node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"` | `0 failed` (exit `0`) |

---

## 6. Risks & Fallbacks

- **Stray trailing newline:** Text-mode writes or `print()` append `\n` (`150` bytes), breaking SHA-256 and hurting the `Size` tie-breaker. *Mitigation:* write raw bytes with `Path.write_bytes()`, assert `not disk.endswith((b"\n", b"\r"))`, and verify `wc -c out/entry.txt` is `149`.
- **Wrong output directory:** Hardcoding `out/entry.txt` fails in the `/output/entry.txt` grader sandbox, while hardcoding `/output/entry.txt` fails unprivileged local runs. *Mitigation:* default to `/output/entry.txt` when `MAKEFUN_OUTPUT_DIR` is unset/blank and use `$MAKEFUN_OUTPUT_DIR/entry.txt` when set.
- **Gate boundary or quote drift:** An altered apostrophe, smart quote, line break, or length > `200` violates the gate or changes the locked text. *Mitigation:* check single-line `1..200` UTF-8 bounds, exact `149`-byte length, and exact SHA-256 both pre-write and post-write.
- **`agy` quota `429` throttling:** Rate limits during headless runs can interrupt planning or build turns. *Fallback model IDs:* planning falls back to `gemini-4-neon-high`; execution falls back to `gemini-4-hydrogen-high`, then `gemini-4-neon-medium`.
- **Truncated tool call on `main.py`:** A cut-off file edit can leave `main.py` malformed. *Fallback:* rewrite `main.py` cleanly inline in one full `write_file` call, apply a clean follow-up `edit_file` pass so `thinking_revised >= 2` still passes, and re-run Steps 2–3.
- **Transcript gate or protected-file drift:** Writing `main.py` in a single message (`thinking_revised < 2`), fewer than `5` assistant text turns, or editing scaffold files fails `makefun check`. *Mitigation:* keep `>= 2` write/edit turns on `main.py` and `>= 5` assistant text turns, verify `git diff 1f7ea37` on protected files (restoring with `git checkout 1f7ea37 -- <file>` if ever dirtied), and confirm `makefun check` reports `0 failed`.
