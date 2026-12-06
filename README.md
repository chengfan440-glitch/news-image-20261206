[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/chengfan440-glitch/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/chengfan440-glitch/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# news-image-20261206 — "Sum up 6 December's world news in one image"

Entry for the make.fun bounty
**[news-image-20261206 — Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206)**.

**STATUS: BUILT AND VALIDATED (follow-up build, 2026-12-06 ~14:15 UTC).**
All 30 slots verified Dec 6 and filled; `draw.py` renders `entry.png`
deterministically (run twice, sha256 matches); main.ts gate and Dec 3
kit CLI check pass (see build record below). Ready for repo + submitter.
Three timed outcomes stay as honestly-framed previews (CFP bracket,
Chess Game 10, Eisenkot announcement — none had landed by render time;
see dec6-research.md follow-up section). F3 (F1 Abu Dhabi GP) carries
the verified race result (Verstappen wins), confirmed 14:34 UTC.
Coverage: 30 stories, 25 countries, 6 continents.

## Build record (follow-up builder, session 9cbc62fb-68a7-4327-8a28-1fedd1e468a4)
- `stories.json` rewritten in full (F6 + B1–B24 filled; F5 confirmed and
  reworded; F2 head names Uzbek Sindarov; numbers strip updated).
- `draw.py` rewritten in full in the follow-up session (identical layout;
  new `pic_ball` pictogram for the SEC final).
- `main.ts` NOT touched — still the scaffolding session's handwritten
  copy (md5 c8739c66af2ac26996ddfcb19fc765bf, verified still matching).
- `dec6-research.md` — follow-up section appended with per-story Dec 6
  source + date evidence, updated exclusion log, and 2025-trap notes.
- Authorship: duplicate session 3e2e6973's only two writes (main.ts,
  draw.py) were already overwritten by the scaffolding session; it wrote
  nothing else in the workdir, so no other file needed rewriting.

## Layout

One-page newspaper front page, 1024×1024, drawn in code with Pillow
(`draw.py`, data-driven via `stories.json`): masthead, numbers strip,
6 featured stories (2 rows of 3, headline + one-sentence body + status
badge + pictogram drawn in code), DATE CHECK line naming the other-day
stories left out, 24 more stories in a 3×8 world-in-brief grid, sources
footer. `draw.py` REFUSES to render while any slot in `stories.json`
is marked `"todo"`.

## Files

- `dec6-research.md` — research brief (read first): per-story Dec 6
  source + date evidence, exclusion log, 2025 traps.
- `stories.json` — 30 slots, all filled with Dec 6-verified stories.
- `draw.py` — renderer (Dec 5 layout adapted; 5 new pictograms:
  clock, chess, race car, trophy, police badge).
- `main.ts` — entrypoint: copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR`, gates PNG/JPEG ≤1 MiB, ≤1024×1024.
- `LICENSE` — MIT.

## Follow-up build — DONE (2026-12-06 ~14:15 UTC)

All 25 TODO slots filled with stories verified as Dec 6 (event date OR
first major reporting dated 2026-12-06). Validation, run in the workdir:

```
python3 draw.py            # render entry.png
python3 draw.py            # again — sha256 must match
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
node ~/workspace/makefun/kits/news-image-20261203-kit/cli/makefun.mjs check ...
```

Kit check: ONLY the Dec 3 kit CLI, never the Dec 4 kit tarball, never
re-download the kit. Expect only `competition_open` (the Dec 3 kit's
own competition closed) and `transcripts_present` (submitter bundles)
to fail.
