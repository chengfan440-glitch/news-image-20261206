# Dec 6 news-image — research notes (builder session, 2026-12-06 ~00:07–01:00 UTC)

## STATUS: SCAFFOLDING ONLY — CORPUS TOO THIN AT ~00:20 UTC

It is **2026-12-06 ~00:20 UTC (Sunday)** — the Dec 6 news day is ~20
minutes old in UTC. Europe is asleep, the US East Coast is still
Saturday evening. After ~20 verification searches, only **5 stories**
are verifiably Dec 6 (4 solid + 1 borderline). The task requires 30.
Almost every "Dec 6" roundup item traces to a Dec 2–5 event (see
exclusion log). **Do NOT pad the image with Dec 5 stories** — the task
forbids reusing Dec 5 numbers, and the submission-quota discipline
forbids a sloppy submit.

**Recommendation: rebuild later in the Dec 6 day, after ~14:00 UTC**
(mirrors the Dec 5 build, which completed at 14:00 UTC). By then
Europe's morning and the US morning news have landed, and the day's
scheduled events have happened: F1 Abu Dhabi GP (13:00 UTC), chess
Game 10 result (~19:00 UTC), CFP bracket (17:00 UTC), Eisenkot's
announcement (evening), Big Ten / American finals (~04:30 UTC),
NBA Cup quarterfinals (~17:00–22:00 UTC). The bounty closes
**2026-12-08T00:00:00.000Z** per the live API (verified this session
via GET /api/competitions/news-image-20261206; $100 pool, top-50,
fee $0, Force_Last, 20 submissions already in at 00:07 UTC). There is
time for an afternoon build + repo + submitter.

**What is ready now (this session):**
- `main.ts` — written fresh in THIS session (story-independent gate+copy).
  The submitter must pin THIS session's transcript file (thinking_reproduces
  counts main.ts lines by first appearance; they first appear here).
- `draw.py` — Dec 5 layout adapted for Dec 6, data-driven via `stories.json`.
  It REFUSES to render until all 30 slots are filled, so a partial image
  can never be mistaken for final. Five new pictograms added (clock,
  chess, race car, trophy, police badge) for the five verified featured
  stories — untested by a render yet; the follow-up builder must check
  them visually when the set completes.
- `stories.json` — the 5 verified Dec 6 stories in featured slots F1–F5;
  F6 + all 24 brief slots marked `"todo"` with the region each should cover.
- `README.md` (draft) + `LICENSE` (MIT, copied from the Dec 5 entry).
- This file — the full verification record, so the follow-up builder does
  NOT re-verify the same traps.

**Follow-up builder's job:** fill the 25 TODO slots in `stories.json`
with stories verified the same way (event date OR first major reporting
dated 2026-12-06), run `python3 draw.py` (deterministic rebuild check:
run twice, sha256 must match), run the main.ts gate, run the kit check
with the Dec 3 kit CLI (expect only `competition_open` and
`transcripts_present` to fail), then hand to the parent for repo +
submitter. If the follow-up builder edits `draw.py`/`main.ts`, that is
fine — the submitter should bundle BOTH this session's transcript AND
the follow-up session's transcript (the entrypoint lines first appear
here, in-window: this session started after the 2026-12-06 00:00 UTC
opening).

## Selection rule (same as Dec 5)

A story counts as Dec 6 if its **first major reporting is dated
6 December 2026 OR the event itself occurred on Dec 6**. Dec 5 events
reported Dec 5 go in the DATE CHECK line, never in headlines. Numbers
are used only as reported on Dec 6 — never reused from Dec 5.

Timezone trap of the day: Dec 6 2026 is a SUNDAY; Dec 6 2025 was also
a Sunday. Check the YEAR on every dateline. Also: Asia-Pacific Sunday
morning news published before 00:00 UTC is Dec 5 UTC (e.g. Sydney
03:23 AEDT = Dec 5 16:23 UTC; Japan 09:00 JST = Dec 5 15:00 UTC), and
US Saturday-evening news published after 00:00 UTC IS Dec 6 UTC
(e.g. SEC final, NBA night games). The Manila Times "Dec 6" edition
is mostly Dec 5 events re-listed — every item in it had to be
re-checked against its original dateline, and almost all failed.

## VERIFIED Dec 6 stories (5)

### Featured (5) — in stories.json slots F1–F5
- **F1 — ISRAEL / DEADLINE: Eisenkot's mandate runs out at midnight.**
  Opposition leader Gadi Eisenkot must tell President Herzog by Sunday
  midnight whether he has formed a government; six Together lawmakers
  who broke with Bennett agreed to merge with Yashar (27 Knesset
  seats); announcement expected Sunday evening. Haaretz dated Dec 5,
  updated Dec 6; Al Jazeera "December 6 deadline looms" Dec 5. The
  deadline itself is Dec 6 — a "today" story (precedent: Dec 5 F3
  "due today"). Headline: "Eisenkot's mandate runs out at midnight".
- **F2 — CHESS / GENEVA: Game 10 today, Gukesh must win with White.**
  World Championship Game 10, Sunday Dec 6, 15:00 CET / 09:00 ET /
  19:30 IST, after a Dec 5 rest day. Sindarov leads 5.5–3.5; Gukesh
  (White) needs wins — at least two of the last five to force
  tiebreaks; Sindarov needs 2 points from five. Chess.com + Sportstar,
  both Dec 5 previews of a Dec 6 event. Headline: "Game 10 today:
  Gukesh must win with White".
- **F3 — F1 / ABU DHABI: Hadjar on maiden pole for season finale.**
  Race TODAY, Sunday Dec 6, 13:00 UTC (17:00 local / 08:00 ET) at Yas
  Marina, final round of 2026. Hadjar (Red Bull) took his maiden pole
  Saturday (1:23.956, +0.117 over Antonelli); Antonelli already world
  champion; Verstappen P4. Pole is Dec 5 — the RACE is the Dec 6 story;
  head/body say "race today" and cite the pole as context. FIA +
  Formula1.com + Autosport. Headline: "Hadjar on maiden pole for
  season finale".
- **F4 — USA / CFB: Playoff bracket revealed at noon ET today.**
  The 12-team College Football Playoff field and matchups announced
  Sunday Dec 6, noon ET on ESPN, after championship Saturday. Knox
  News live blog (Dec 5) confirms the Dec 6 reveal time. Headline:
  "Playoff bracket revealed at noon ET".
- **F5 — INDIA / POLICE: Modi at police chiefs' meet, final day
  (BORDERLINE).** 61st DGP/IGP conference, Tirupati, Dec 4–6; Modi
  attends Dec 5 and 6, Sunday is the final day. Telegraph India piece
  dated 06.12.26, 04:55 AM, on the "dimaagi Naxals" / cyber / Gen Z
  deliberations — but those deliberations were Saturday's. The Sunday
  session itself is a Dec 6 event; the follow-up builder MUST verify
  Sunday-session reporting before submitting, and reword the body if
  the Sunday session produced its own news. Headline: "Modi at police
  chiefs' meet, final day".

### Numbers-strip candidates (Dec 6 only)
5.5-3.5 CHESS • 12 NOON ET CFP • MIDNIGHT EISENKOT • 13:00 UTC F1 RACE.
(Strip width untested — draw.py refuses while slots are TODO; the
follow-up builder must watch the strip assertion on first render.)

### Date-check line candidates (other-day stories left out)
F-16 down off Hormuz (5 Dec) • Fujian tunnel fire 26 (5 Dec) •
Hasan executed by firing squad (5 Dec) • Reko Diq mine attack
(5 Dec) • Trump Reagan Library speech (4 Dec) • Saudi missile
intercept (5 Dec) • Gaza flooding (5 Dec) • ICE San Antonio
shooting (4 Dec) • Japan household support $18.8B (5 Dec) •
Henna UNESCO (3 Dec) • Vietnam rail rescue (2 Dec) • Corgis
parade (5 Dec). Keep the line to what fits (~4 items at 12pt).

## EXCLUSION LOG — every candidate checked, with its real date

Dec 5, 2026 (NOT Dec 6 — date-check line only):
- F-16 down off Hormuz (event + first reporting Dec 5; Dec 5 F1).
- Reko Diq copper-mine attack, Pakistan (event early Dec 5 PKT;
  Dec 5 F2). NOTE: later reports say eight killed incl. Australian
  and South African nationals — a new toll on the same Dec 5 event,
  not a Dec 6 story (precedent: Dec 5 rejected "Papua toll 64").
- Fujian tunnel fire, 26 dead (Reuters Dec 5; Dec 5 B17).
- Nidal Hasan executed by firing squad (Dec 5, 1:17 p.m. CST;
  Dec 5 F3, supplement-verified).
- Saudi-led coalition intercepts Houthi missile toward Riyadh
  (Reuters dateline "Dec 5"; early Saturday Dec 5) + Farasan port
  attack (same Dec 5 Reuters story).
- Gaza flooding / 12 camps flooded (AP updated Dec 5 05:40 IST;
  Al Jazeera "on Saturday" Dec 5; WHO meningitis 570 was a Dec 4
  briefing).
- Trump names Waltz press secretary (AP updated 1:03 AM EST Dec 5).
- MI6 chief warns AI peril / 600,000+ Russian troops killed
  (Reuters Dec 5, Doha; Dec 5 F4).
- Australia heatwave / Sydney 40°C Friday (Reuters Dec 5; Dec 5 F5).
- Japan ¥70tn defence budget (Jiji Dec 5; Dec 5 F6).
- US Democrats seek Iran-war funding curbs in shutdown talks
  (AP published Dec 5, 10:32 AM EST).
- China space-weapon test (Reuters exclusive Friday Dec 4; Paparo
  comments at Reagan Forum Saturday Dec 5; follow-up dated Dec 5).
- China-linked "Artex" AI hacks (Fox Dec 5 00:23 UTC; Dec 5 B3).
- ICE shooting, San Antonio (Friday Dec 4 afternoon, 1:10 p.m.;
  CNN URL 2026/12/04; first reported Dec 4/5 — NOT Dec 6).
- Corgi Christmas-jumper parade, London (Saturday Dec 5; AP photos
  Dec 5 21:30/21:45; Mirror 17:53 Dec 5).
- Japan household support up to $18.8B/yr (Reuters dateline
  "TOKYO, Dec 5"; Nikkei report).
- Ghana/South Africa edge closer to 2027 Women's World Cup
  (Reuters Sat Dec 5 19:15 UTC; matches played Dec 5 in Morocco).
- NBA Cup quarterfinals Hawks 107–98 76ers, Spurs 129–122 Mavs
  (played Dec 4 US time / Dec 5 PHT; Wembanyama 40).
- ACC title Wake Forest 34–31 Miami (Dec 5, 03:25 PM ET);
  MAC Toledo 17–16 Buffalo (Dec 5 afternoon); Big 12 Utah 34–33
  Texas Tech (Dec 4, per Wikipedia — the JKN piece saying Dec 5
  is wrong); Pac-12 Boise State 28–17 San Diego State (Dec 4);
  CUSA Jacksonville State 20–17 Liberty (Dec 4); Sun Belt Georgia
  Southern 41–17 Louisiana Tech (Dec 4); Mountain West New Mexico
  30–27 North Dakota State (Dec 4).
- F1 Hadjar maiden pole (qualifying Saturday Dec 5, 1:23.956) —
  the POLE is Dec 5; only the RACE is Dec 6.
- UFC Adesanya vs Kopylov, Riyadh (Saturday Dec 5 evening).
- WBBL final, Sydney Sixers vs Perth Scorchers (Saturday Dec 5
  7:20pm AEDT).
- UN News in Brief: Guterres/West Bank churches, Ebola vaccine
  trial, Yemen Taiz water (published Dec 1–2, NOT Dec 6).
- Seoul clinic radiographer mixed bleach into injections
  (police announced Dec 3; warrant sought Dec 3–4; incident October).
- Nvidia $11.4M chip truck vanished Oakland→Texas (Aug 29 theft;
  reported Nov 5–6; no Dec 6 development).
- Drake Fortnite "Out of Time" concert (Saturday Dec 5, 2pm ET).
- Australia SVNS Cape Town results (Australia Women 48–5 Spain,
  Men 12–0 Spain / 12–40 Argentina — played Dec 6 AEDT but that is
  Dec 5 16:23–17:54 UTC; Dec 5 UTC).

Dec 4, 2026:
- Trump Reagan Library speech ("Trump revolution", $1.5tn defence)
  — speech Friday Dec 4 (NY Post / Breitbart URLs 2026/12/04).
  The AP story re-listed in Dec 6 editions is Dec 4/5 reporting.
- US jobs −6,000 (Dec 4; Dec 5 date-check item, still out).
- Korea–Mercosur FTA resume, Lula Mercosur warning, Nigeria
  Plateau 30, Gambia vote, Kenya Quad, NZ recount, Oceania
  basketball, EU war-crimes warning, Kremlin stance, SpaceX
  gatekeeper, SpiceJet grounding, Semeru, Doha Forum, IDF West
  Bank crackdown, Nobel lights, HCMC blast, Norway migraine app
  — all Dec 5 set stories, all Dec 5. NOT reusable for Dec 6.

Dec 3, 2026:
- Henna added to UNESCO list for India (decision Dec 3, Xiamen;
  announced Dec 4; India's 17th element).
- Korea–Japan January summit at hot spring resort (sources Dec 3).
- Seoul winter rain 38.7mm, 3rd-highest December day since 1907
  (rain Dec 5, reported Dec 5 — listed here only to avoid confusion:
  the Dec 6-morning Korean digest re-lists it; the EVENT is Dec 5).

Dec 2, 2026:
- Vietnam rail rescue, Da Nang (incident Wednesday Dec 2; NYT
  interview Friday Dec 5; first reporting Dec 3).
- North Korea missile launches "on Sunday" (newsonjapan, undated
  — no Dec 6 2026 verification; do not use).

## 2025 TRAPS — look like Dec 6, are Dec 6, 2025. NEVER use.
- SEC Championship 2024: Georgia 22–19 OT over Texas (Dec 7, 2024)
  — search results for "Georgia beats Texas SEC" surface this 2024
  final FIRST. The 2026 game was still 24–10 Georgia in the 4th
  quarter at ~01:00 UTC Dec 6. Do NOT use 22–19 for 2026.
- FIFA World Cup 2026 draw was Dec 5, 2025 (see Dec 5 brief).
- Ashes 2nd Test, Gabba — Dec 5, 2025 (see Dec 5 brief).
- Any "Friday, December 6" dateline is 2025 (Dec 6 2025 was a
  Friday). Dec 6 2026 is a SUNDAY; "Sunday, December 6" with the
  year 2026 is the right one.

## Still unverified (follow-up builder: check before use)
- SEC championship final result (Georgia led Texas 24–10, 12:15
  left in 4th, last live update 07:09 PM ET Dec 5 = 00:09 UTC Dec 6;
  final whistle ~01:00–01:15 UTC). First reporting of the final
  result is Dec 6 UTC — a clean Dec 6 story once confirmed. Likely
  F6.
- Big Ten final Indiana vs UCLA (8pm ET kickoff Dec 5; ends
  ~04:30 UTC Dec 6) and American final North Texas vs UTSA (same
  window) — results are Dec 6 UTC.
- NBA Cup quarterfinals Dec 6 US: Boston at Detroit (08:30 CST),
  Memphis at Portland (11:00 CST) — results ~Dec 6 17:00–22:00 UTC.
- Fukuoka International Marathon (Sunday Dec 6, 12:10 JST start
  = 03:10 UTC) — result ~05:30 UTC.
- F1 Abu Dhabi GP result (race 13:00 UTC) — winner, constructors
  P3 (Red Bull vs McLaren).
- Chess Game 10 result (~19:00 UTC) — Gukesh win/draw/loss changes
  the story; update F2 body or move to a results brief.
- Eisenkot announcement (Sunday evening, ~18:00–20:00 UTC) —
  government formed or mandate lapses; update F1.
- CFP bracket (noon ET = 17:00 UTC) — the 12-team field itself
  becomes the story; update F4 with seeds.
- Reko Diq "eight killed" toll — confirm first-reporting time;
  if Dec 6 UTC, it is still the Dec 5 event (Papua-64 precedent:
  not a headline). Note only.
- Any Dec 6 South America / Africa / Oceania story (none verified
  yet — the set currently has NO Africa, NO South America, NO
  Oceania; the follow-up build must add all of these — that is the
  main gap, not just the count).
- Any Dec 6 Central America / Caribbean story (none found).

## Coverage so far (5 stories)
Countries: Israel, Switzerland, India, Uzbekistan, UAE, USA, France
(Hadjar). Continents: Asia, Europe, North America, (Oceania/Middle
East via UAE — weak). MISSING: Africa, South America, Oceania, and
a real Europe story beyond chess/F1. The follow-up build must add
all of these.

## Bounty facts (fetched 2026-12-06 00:07 UTC, live API)
Title: "Sum up 6 December's world news in one image". Program/v1.
Opens 2026-12-06T00:00:00.000Z; entries close
**2026-12-08T00:00:00.000Z** (48h). $100 pool, top-50 (1st $20,
2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20). Fee $0. Force_Last.
Judge glm-5.3-flash; criteria date + breadth + readability +
fidelity + craft. 20 submissions already in at 00:07 UTC — several
recycle Dec 5 stories (e.g. "Fujian tunnel fire kills 26" in a
title submitted 00:04 UTC); our edge is genuine Dec 6 dating.
Kit: use ONLY the Dec 3 kit CLI at
~/workspace/makefun/kits/news-image-20261203-kit/cli/makefun.mjs.
NEVER the Dec 4 kit tarball (flagged, never unpacked). Never
re-download the kit. If the kit CLI or any step triggers an
execution-risk / security notice, STOP that step and report it.


---

# FOLLOW-UP BUILD — 2026-12-06 ~14:02–14:45 UTC (session 9cbc62fb-68a7-4327-8a28-1fedd1e468a4)

## Status: ALL 30 SLOTS FILLED AND VERIFIED

All 25 TODO slots (F6 + B1–B24) filled with verified Dec 6 stories.
F5 (borderline) CONFIRMED via Sunday-session reporting. F1, F2 and F4
stay as honestly-framed previews: at build time (~14:15 UTC) the CFP
bracket lands 17:00 UTC, Chess Game 10 lands ~19:00 UTC, and
Eisenkot's announcement lands Sunday evening. None of those three
outcomes was invented. **F3 (F1 Abu Dhabi) is now a verified RESULT:**
the race finished ~14:33 UTC and the winner was verified at 14:34 UTC
(RacingNews365 results page) and incorporated before the render.

**Dispatch-premise correction:** the 22:00 CST dispatch said timed
outcomes "have now landed". That was WRONG at 14:00 UTC — only the
SEC/Big Ten/American finals (overnight UTC) and the NBA Cup
quarter-finals (Sat night US / Dec 6 UTC reporting) had landed. CFP,
Chess and Eisenkot had not. The F1 race was mid-race. This section
records what was actually verified at build time, not what the
dispatch assumed.

## What was filled (per-slot Dec 6 source + date evidence)

### Featured
- **F6 — USA / SEC: Georgia takes final SEC crown, 34-17.** NBC Sports /
  AP / StatMuse / SI / theScore / 247Sports / Fox / USA Today, ALL Dec 6.
  Final whistle ~01:00–01:15 UTC Dec 6 (game played Sat Dec 5 US); first
  reporting of the final result is Dec 6 UTC. Georgia's 3rd straight SEC
  title; 35th and final SEC Championship Game; Stockton threw/ran for TDs;
  Arch Manning Texas. **Do NOT use 2024's 22–19 OT score.**
- **F5 — CONFIRMED (was borderline).** 61st DGP/IGP conference concluded
  Tirupati Sunday Dec 6. Modi called for a 10-year roadmap for modern
  policing, economic security as policing priority, follow-the-money /
  return victims' money, build on Maoist gains, better crowd management,
  tourist police, standard safety checklists. Sources: Assam Tribune Dec 6,
  Greater Kashmir Dec 6, Deccan Herald Dec 6 16:25 IST, Hindu BusinessLine
  Dec 6, New Indian Express Dec 6, Bharat Express Dec 6. Modi also paid
  homage to Ambedkar on Mahaparinirvan Diwas in Tirupati Dec 6 (Statesman,
  HiIndia). Body updated from "drug-free India by 2029" to the 10-year
  roadmap.
- **F1 — Eisenkot deadline (preview, unchanged).** Deadline midnight Dec 6;
  announcement expected Sunday evening, not yet landed ~14:15 UTC.
- **F2 — Chess Game 10 (preview, head updated to name Uzbek Sindarov).**
  Game started 15:00 CET = 14:00 UTC; result ~19:00 UTC, after this build.
- **F3 — F1 Abu Dhabi (RESULT VERIFIED 14:34 UTC, stories.json updated).**
  Race 13:00 UTC, 58 laps. VERIFIED: Verstappen wins (late pass on Piastri
  on the penultimate lap), Piastri 2nd, 2026 champion Antonelli 3rd, Norris
  4th, Russell 5th, polesitter Hadjar 8th (RacingNews365 2026 results page,
  published 2026-12-06T15:33:00+01:00, crawled 14:34 UTC; corroborated by
  crash.net live blog lap-40 order). Head/body now carry the result; badge
  FINAL/GREEN. At ~14:11 UTC (lap 40) the order was Norris, Piastri,
  Antonelli, Verstappen, Russell (crash.net live). Antonelli already world
  champion (427 pts, 10 wins); Hadjar on maiden pole. **The "Norris wins /
  Verstappen wins + Norris champion 423-421" results describe DECEMBER
  2025, not 2026 — never use them.**
- **F4 — CFP bracket (preview, unchanged).** Reveal noon ET = 17:00 UTC.

### Briefs B1–B24 (all verified Dec 6; full source notes in stories.json)
- **B1 USA/Washington:** Trump posted on Truth Social Sunday Dec 6 calling
  the Fort Hood execution an "act of justice" (Malay Mail Dec 6 10:13 MYT;
  GMA Dec 6 6:17am; Free Press Journal Dec 6 08:45 IST). The execution
  itself was Dec 5 — B1 is the Dec 6 statement, a different news item.
  Shutdown/Iran talks: no Dec 6 development (no deal; AP original Dec 5).
- **B2 USA/NBA Cup:** Celtics 117-103 Pistons; Grizzlies 102-88 Trail
  Blazers (AP via StatMuse, Kuwait Times, ABS-CBN, USA Today, all Dec 6).
  Sat-night US games; first reporting Dec 6 UTC. Scaffolding note saying
  the quarter-finals were "played Dec 6 US" was WRONG — they were already
  played; results are the Dec 6 story.
- **B3 USA/Big Ten:** Indiana 31-21 UCLA, 2nd straight title (NBC Sports,
  247Sports, UCLA site, IndyStar, theScore, all Dec 6). Wayne Knight MVP.
- **B4 USA/American:** UTSA 39-38 North Texas OT, first American title
  (official goutsa.com Dec 6; Field Level Media; Yardbarker). **Score 39-38
  (official); AP syndication text "38-37" in some outlets is wrong.**
- **B5 UK/London:** Ryan Cornelius + Charles Ridley freed after 18 years in
  Dubai; landed Heathrow Sat evening Dec 5; FCDO confirmed Dec 6 (Manx
  Radio / Sky News published 2026-12-06T11:03:00Z; Glasgow Times; The Times).
- **B6 France/Paris:** Tug strike day 5 — "Maritime traffic was reported
  completely paralysed in major ports" Dec 6 (ProtestTracker, last report
  2026-12-06 00:00 UTC, checked 09:50 UTC; Horizon Dec 6). 16 ports;
  unions extended Dec 5 for 72h to 07:00 Dec 8.
- **B7 Germany/Berlin:** Greens federal party conference final day Sunday,
  focus AI/digitalization; Brantner + Banaszak re-elected, Giegold first
  Secretary General (hubu.de published 2026-12-06T09:50:42Z).
- **B8 Ukraine/War:** Russia 127 drones overnight Dec 6; 13 killed, 62
  injured over the past day (Kyiv Independent Dec 6 2:31pm; Moldova1 Dec 6
  10:45).
- **B9 Russia/Moscow:** Putin told the United Russia 24th congress in
  Moscow on Sunday that sanctions "has never happened and will never happen"
  to crush Russia; Medvedev re-elected chairman (Eastern Herald published
  2026-12-06T13:44:56Z; Xinhua Dec 6).
- **B10 Saudi/Riyadh:** Coalition said early Sunday it intercepted and
  destroyed a Houthi drone launched toward the Riyadh region (AA Dec 6).
  Early-Sunday Dec 6 event. The Dec 5 coalition operation announcement is
  NOT the headline.
- **B11 Qatar/Doha:** Steinmeier keynote, Doha Forum Day 2 (Sunday): US-Iran
  war "costly, dangerous, unwise, avoidable" (Fana News / QNA published
  2026-12-06T12:30:54Z; Archynetys Dec 6 13:20 UTC).
- **B12 Gaza/Strike:** IDF kills Hamas military wing chief Nafez Sabih in
  an overnight Gaza City strike (~5am, al-Quds Tower); 4-6 killed incl 2
  children (JPost, Al Jazeera, Reuters, Times of Israel, Haaretz Dec 6
  07:39 IST, Nikkei Dec 6 17:52 JST). Spelling: "Nafez Sabih" per JPost/ToI.
- **B13 Israel/West Bank:** 18-year-old Ahmad Mohammad Abdul Razzaq Abu Sell
  shot late Saturday in Beit Fajjar, died en route to hospital (Haaretz Dec
  6 03:28 IST; AA Dec 6); tear-gas raid on Nablus Sunday (Wafa Dec 6).
  First reporting Dec 6 UTC.
- **B14 Japan/Tokyo:** Fukuoka International Marathon 2026 CANCELLED — first
  time in history — heavy rain/thunder, Level 4 landslide warning, flooding
  (Wikipedia citing the organising committee, 6 Dec 2026; Particle News
  published 2026-12-06T02:20Z). Race due 12:10 JST Dec 6, 80th edition.
  **Trap:** 2021 winner Michael Githae 2:07:08 / 2:07:51 surfaces first in
  search — that is 2021, NOT 2026. No 2026 winner exists.
- **B15 S. Korea/Seoul:** President Lee Jae Myung + first lady moved back
  into Cheong Wa Dae (Blue House) Sunday afternoon, after 1,672 days
  (Korea Herald published 2026-12-06T15:37:31+09:00).
- **B16 China/Beijing:** Shanghai 26.6°C Sunday, Dec record for the 2nd
  consecutive day (Sat 25.2°C at Xujiahui, beating 24.1°C from 1921);
  Beijing heavy snowstorm, first of the season, yellow blizzard alert 10am
  (Global Times Dec 6; Malay Mail Dec 6 16:46 MYT; People's Daily/Xinhua
  Dec 6 16:01).
- **B17 India/Delhi:** Security beefed up in Mathura after a 'kar seva'
  call; several detained (IANS Dec 6). Different city/story from F5.
- **B18 Pakistan/Islamabad:** German FM Johann Wadephul met DPM/FM Ishaq
  Dar at the Foreign Office on Sunday; 75 years of ties; Pakistan sought
  German/EU cooperation vs terror outfits; Reko Diq briefed (Dar called it
  India-sponsored) (The News Dec 6; Khabr Dec 6; AA Dec 6). The Reko Diq
  toll is Dec 5 — NOT a headline; only the Dec 6 talks count.
- **B19 Indonesia/Jakarta:** Magnitude 5.1 quake, 89km NE of Bangkalan,
  depth 595km, BMKG (Fana/QNA published 2026-12-06T10:30:53Z).
- **B20 Australia/Sydney:** Heatwave Sunday, 40°C+ across inland
  NSW/Queensland/Victoria/SA/WA; Maree 47°C, Birdsville 45°C; extreme fire
  danger Wimmera/Mallee; SA fire bans in 9 districts (BytesEU Dec 6;
  Vietnam.vn Dec 6; ABC via WorldPulse). Dec 5 Sydney 40°C Friday story
  is out — Dec 6 is a new day's conditions.
- **B21 New Zealand/Wellington:** Acting PM Christopher Luxon said Sunday
  he will be acting finance minister from Dec 9 as government-formation
  talks drag after the Nov 7 election; coalition 65/130, one short of a
  majority (Reuters Dec 6 via WDSM / Edge Singapore Dec 6).
- **B22 Nigeria/Abuja:** Presidential candidate Peter Obi cancelled all
  Sunday engagements to mourn Plateau dead (ETV Bharat Dec 6 18:09 IST;
  Telegraph Nigeria Dec 6; TheCable Dec 6 14:21; Punch Dec 6). **Toll:
  72 (Amnesty Sat) vs 80 (Berom Youth Sun) vs 89 (TheCable "reportedly")
  — attribute, do not present a single unqualified toll. The head carries
  no toll figure.**
- **B23 Paraguay/Asunción:** South American Cross Country Championships,
  Asunción, Sunday Dec 6, 39th edition, 6 races, 6 nations (Watch
  Athletics Dec 6). No winners verified at build time — the head states
  the event, not a winner.
- **B24 Spain/Valencia:** Agnes Ngetich (Kenya) won the Valencia Marathon
  on Sunday Dec 6 in 2:15:31, opening half 1:04:54 (Watch Athletics
  published 2026-12-06T10:05:52Z, updated 14:08). Shauri 2nd 2:16:16,
  Kebede 3rd 2:16:26; seven women sub-2:20. **Time: article text 2:15:31
  vs results table 2:15:30 — use 2:15:31 (article text).** Men's winner
  Tesfaye Deriba 2:03:11 per article title only, not opened/verified —
  do not use. Label is Spain (venue); Kenya named in the head.

## Numbers strip (updated)
34-17 SEC • 31-21 BIG TEN • 39-38 AMERICAN • 2:15:31 VALENCIA.
(Replaces the scaffolding strip: 5.5-3.5 CHESS • 12 NOON ET CFP •
MIDNIGHT EISENKOT • 13:00 UTC F1 — those four are still preview items,
not results.)

## Coverage (final, 30 stories)
Countries (25, explicit in labels/heads/bodies): Israel, Switzerland,
UAE, USA, India, Uzbekistan (F2 "Uzbek Sindarov"), UK, France,
Germany, Ukraine, Russia, Saudi Arabia, Qatar, Palestine (Gaza +
West Bank), Japan, South Korea, China, Pakistan, Indonesia,
Australia, New Zealand, Nigeria, Paraguay, Kenya (B24 head),
Spain (B24 label, Valencia venue). Continents: Asia, Europe,
North America, South America, Africa, Oceania — 6. Gaps filled:
Africa (Nigeria, Kenya), South America (Paraguay), Oceania
(Australia, New Zealand), true Europe (UK, France, Germany,
Ukraine, Russia, Spain).

## EXCLUSION LOG — follow-up additions (all checked Dec 6)
- France halving Russian tourist visas — Barrot announced Sat Dec 5 in
  Narva, Estonia (Kyiv Independent/Kyiv Post/Straits Times all Dec 5);
  Al Jazeera published Dec 6 but the event is Dec 5. NOT a headline.
- Russia drone wave numbers (417 intercepted overnight; 484 heading to
  Moscow region; 91 destroyed) — claims by the Defence Ministry / Moscow
  mayor (news.az live Dec 6), not independently verified. NOT used.
- Lula surgery — procedures Sat Dec 5 in São Paulo; first major reporting
  Dec 6 (Malay Mail Dec 6 09:14 MYT, Gulf News Dec 6 07:39). Dec 6-reporting
  story, kept as B23 backup only.
- Papua unrest toll (64 killed, 69 injured, 11,000+ displaced; Shia Waves
  published 2026-12-06T08:45:29Z) — event span unclear; the M5.1 quake
  was preferred for B19.
- Korea record winter rain (Gyeongju 103.5mm; Seoul 42.5mm; Daegu 58.5mm
  breaks 69-year Dec daily record; 37 regions) — verified Dec 6, kept as
  B15 backup; Blue House return used instead.
- China coast guard water cannon at a Philippine vessel — event Saturday
  Dec 5, reporting Dec 6 (Reuters Dec 6). NOT a headline; B16 backup only.
- NDLEA seizures announced Sunday Dec 6 (1kg meth in fufu; 120,000
  bottles codeine syrup) — verified, kept as B22 backup.
- Labour second recount win (Wairarapa + Hamilton East, Reuters Dec 6
  01:22 UTC) — verified, kept as B21 backup.
- BBC licence fee proposals / "Netflix poll tax" criticism (Dec 6) —
  checked, not used (UK slot filled by the stronger Cornelius story).
- Indian woman's body found in a Harrow shallow grave (reported Dec 6
  12:03 IST) — event Nov 5, murder probe launched Thursday. NOT a
  Dec 6 headline.
- Canada women's wheelchair rugby world title, Paris Dec 6 (beat Great
  Britain 52-43) — verified, kept as France-venue backup.
- Le Pen due to address Meloni's Brothers of Italy conference in Rome
  Sunday Dec 6 — event Dec 6, Italy venue; not used.
- South American Cross Country Championships winners — event verified
  Dec 6, winners not verified at build time; head states the event only.

## 2025 TRAPS — follow-up additions
- **F1 Abu Dhabi 2025 results flood every search:** "Verstappen won the
  race, Norris finished 3rd and became world champion 423-421" is the
  DECEMBER 2025 race (today-f1.com, sillyseason.com, dolcemag.com,
  pitpass.com, Red Bull Content Pool — all describing 2025, some
  re-dated by search). The 2026 race was still running at ~14:20 UTC
  Dec 6 (lap ~40-45/58; Norris leading). NEVER use the 2025
  Verstappen/Norris/Piastri result for 2026.
- **Fukuoka 2021 winner:** Michael Githae 2:07:08 / 2:07:51 surfaces
  first — 2021, not 2026. The 2026 race was cancelled; there is no
  2026 winner.
- **SEC 2024:** Georgia 22-19 OT over Texas (Dec 7, 2024) still surfaces
  first for "Georgia beats Texas SEC". 2026 final: Georgia 34-17.
- **Valencia marathon time:** article text 2:15:31 vs results table
  2:15:30 — use the article text.
- **UTSA score:** AP syndication "38-37" vs official UTSA "39-38" —
  use the official box score.
- **Plateau toll:** 72 vs 80 vs 89 across sources — attribute, do not
  state one figure.
- **Sabih spelling:** Sabih / Sbeih / Sobaih / Nafez / Nafiz — use
  "Nafez Sabih" (JPost / Times of Israel).

## Authorship (follow-up builder)
- `stories.json` — rewritten in full in follow-up session
  9cbc62fb-68a7-4327-8a28-1fedd1e468a4 (all 30 slots, incl. F1–F5
  re-written with F5 body updated, F2 head updated, numbers strip
  updated, sources updated).
- `draw.py` — rewritten in full in follow-up session
  9cbc62fb-68a7-4327-8a28-1fedd1e468a4 (identical layout; added
  pic_ball for F6, registered "ball" in PICS; docstring updated).
  `main.ts` NOT touched (still the scaffolding session's handwritten
  copy, md5 c8739c66af2ac26996ddfcb19fc765bf — verified still matching).
- This follow-up section — written in follow-up session
  9cbc62fb-68a7-4327-8a28-1fedd1e468a4.
- Duplicate session 3e2e6973-c08f-4847-b67f-4c5b0fd80759: its only two
  writes (main.ts seq 59, draw.py seq 63) were both already overwritten
  by the scaffolding session; it wrote nothing else in the workdir.
  No other file needed rewriting on authorship grounds.
