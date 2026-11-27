# GATE LOG — news-image-20261127 v1

- Repo: https://github.com/flamsx/news-image-20261127
- Commit: d0c73a478a442eb37d53b668ead5785ced8ba9c0 (main)
- entry.png: 1024x1024, 233,410 bytes, md5 5f3d90bdc20c42d2cd770ae03785470f
- Deterministic: 2 render runs byte-identical; main.py output byte-identical to entry.png
- main.py: stdlib-only (os + shutil); `grep -r "PIL\|draw" main.py` EMPTY
- Stories: 35 total, 10 regions (East Asia 5, SE Asia 3, South Asia 3,
  Europe 6, Middle East 3, N. America 2, Latin America 1, Oceania 5,
  Sub-Saharan Africa 1, Global 6). Max region 17.1% (soft cap 25% OK).
- Sport/markets: cricket NZ 246-5, Michigan State 70-67, F1 Piastri
  1:20.055, markets wrap + Europe rally + Black Friday.

## Gates (all passed)
- (a) 300px: date + masthead + stat strip + hero headlines + map readable
  (checked gate-300.png render; briefs are microtext, as in winners).
- (b) 300px proofread: no garbled text; hero chart/source overlaps found
  in v1 render and FIXED (decks shortened to 2 lines, visuals moved up).
- (c) Dates: all 35 first-reported 27 Nov 2026, verified against original
  outlet URLs. All 12 bank-unverified leads resolved as DATE TRAPS
  (26 Nov or earlier) and moved to DATE CHECK, none used. Iran-Gulf
  warning dropped too (call was Thu 26 Nov).
- (c2) Numbers: Korea +96.8%/+294.4% (Reuters poll, attributed);
  Japan 56.3tn yen = $353bn; Brent $96.14; NZ 65/130 seats; Duterte 85;
  UK auto 64,141; Hetero 300,000 vials; Gavi $214m; rand 17.37;
  Bangladesh $254m; F1 1:20.055 vs 1:20.520; NRF +4.2% / $1tn;
  quake M5.3 (multi-agency); India-US tariffs 17% vs 25%.
- (d) Field spread: 10 regions, sport + markets present.
- (e) Tags: every card tagged OFFICIAL/CONFIRMED/REPORTED/CLAIM per
  source type (OFFICIAL = govt/court/company statement or official
  result; CONFIRMED = 2+ outlets, only the quake; REPORTED = 1 wire).
- (f) DATE CHECK v2: 12 excluded items WITH dates + "+15 more first
  reported 24-26 Nov" + "Not yet:" line (Duterte trial 30 Nov,
  Korea data 1 Dec, EU summit 17 Dec).

## Research notes
- Bank started 24 verified + 12 unverified + 15 excluded.
- Fresh verified adds (9): UN famine warning, Gavi malaria funds,
  SA rand, Bangladesh orders shift, US pushed Venezuela/Iraq on OPEC,
  Norse Atlantic leases, SAP security incident, Europe Friday rally
  (WSJ), Saudi coalition 50 Houthi targets (Gulf News), Solomon quake
  M5.3, CPTPP accession talks, India-US trade deal near.
  (NZ lunch story upgraded to stumps 246-5, same slot.)
- Dropped from bank: Iran-Gulf warning (event Thu 26 Nov).
- Excluded additions (12, all date traps): Irbil protest, UK train
  verdict, Merz budget, Macron-Le Pen, Pope prison ministry,
  California king tides, Nigeria PTAD backlog, Twifo Praso clash,
  Paris monarchist disruption, Ukraine-Libya, Natsal study, HK fire
  anniversary. Trump "victory at hand" / GDP probe / Thanksgiving post
  also 26 Nov (not in entry, noted here).
