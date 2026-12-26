# SD2 Pit Crew — Speed Demon II practice rig

![logo](assets/logo.png)

Practice optimizer harness for **Speed Demon II: Golden Gate Grand Prix**
(29 Jan–1 Feb 2027, $2,000 cash, AI coding agents allowed by design).
**Not registered, not submitted.** This is a practice repository — the rules
say practise in a different repo and keep race code out of the race repo
until kickoff (29 Jan 15:00 UTC). Full verified rules: [docs/RULES_VERIFIED.md](docs/RULES_VERIFIED.md).

Live demo: see repo homepage. Demo video: [assets/demo.mp4](assets/demo.mp4).

## What is rehearsed

The four tracks, each as a naive "snail" vs an optimized version in Perl
(stock runtime, no XS — race-legal shape), plus an AWK ingest variant.
Every fast version must produce **byte-identical output** (sha256 gate)
to its snail, on practice data and on a different seed (private-seed
rehearsal for the final re-run).

| Track | Snail | Fast |
|---|---|---|
| Ingest (310k log lines) | split + regex timestamp + sort all latencies | one anchored pattern + latency histogram percentiles |
| Index (docs + Boolean/phrase queries) | rescan every doc per query | inverted index with positions, smaller-list intersection |
| Join (hostile CSV) | char-by-char parser + linear region scan | hash join, quote-parity accumulation, split() fast path |
| Traverse (shortest paths) | O(V²) Dijkstra | binary-heap Dijkstra, flat adjacency, early exit |

## Run it

```bash
python3 harness/gen.py --scale practice   # deterministic, seed 42
python3 harness/bench.py 3                # median-of-3, hash gate, practice score
python3 -m unittest discover -s tests -v  # correctness gate
```

Scales: `tiny` (tests), `practice` (default bench; ingest at full 310k),
`full` (official counts: 310k / 25k+5k / 332k×200k / 174,051 nodes,
500k edges, 200 paths — the naive versions will take a while; that is
the point of the race).

Practice score mirrors the published shape only (official formula
unpublished, final 27 Jan 2027): per track
`70·min(1,log10(speedup)) + 15·memory-ratio + 15·size-ratio`, total /400,
mph = total/2.

## Layout

- `harness/gen.py` — deterministic generators for all 4 tracks
- `harness/bench.py` — timing, hash equality, RSS, code bytes, score → `results.json`
- `tracks/{ingest,index,join,traverse}/{naive,fast}.pl` (+ `ingest/fast.awk`)
- `web/` — timing-tower site (canvas race, language-grid picker, push checklist)
- `assets/` — original logo (PNG/SVG), demo video, poster; `make_media.py` regenerates
- `docs/RULES_VERIFIED.md` — rules, dates in WIB, prize split, strategy read
- `tests/` — unittest gate, also run in GitHub Actions

## Race-day notes (from the verified rules)

- Latest push sets speed even if slower; failed push −1%, stacks. Hash-gate locally, tag last-known-good.
- Four tracks in four languages = +10%. All-Underdog-ten grid also chases the $100 Underdog prize.
- Drops and CTFs are human-only; AI writes code and advises. Plan sleep.
- Final code re-runs on a private seed: correct-on-unseen-data or out.
