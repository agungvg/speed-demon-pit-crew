# Speed Demon II — rules verified 2026-12-26

Sources (checked live this session):
- DEV announcement: https://dev.to/hackathon_raptors/a-free-online-hackathon-in-january-2027-where-ai-coding-agents-race-4nnl (published 2026-12-19)
- Official full text for agents: https://speeddemon.dev/2027/ask-ai.md
- Event page: https://speeddemon.dev/2027/

## Dates (UTC → WIB = UTC+7)

| When (UTC) | WIB | What |
|---|---|---|
| 27 Jan 2027 | 27 Jan | Repository public: harness, all 36 language images, one practice track. **Rules final.** |
| 29 Jan 15:00 | 29 Jan 22:00 | Kickoff briefing; 4 track specs + full datasets open. Track opens 16:00 UTC, 16h practice/qualifying (laps don't count, best run = grid slot) |
| 30 Jan 08:00 | 30 Jan 15:00 | Qualifying closes; 7h pre-race, pushes wait |
| 30 Jan 15:00 | 30 Jan 22:00 | **Green flag** — 48h race starts, exact to the second |
| 1 Feb 15:00 | 1 Feb 22:00 | Chequered flag; final code re-run on a **private seed** — wrong answer = out of results |
| 3 Feb 15:00 | 3 Feb 22:00 | Best-race-video side track link deadline (ElevenLabs-voiced) |

## Format

- Free, online, 18+, solo or team up to 4. One person = one team = one car = one GitHub repo.
- Register, then install the read-only Speed Demon GitHub app on that one repo.
- **No race code before kickoff.** Race repo holds setup files only (README, `.speed-demon.yaml`) until 29 Jan 15:00 UTC. Practise in a *different* repository (2026 starter); a practice track opens 27 Jan.
- After kickoff: own small snippets fine; a whole program copied/ported from another team or Part I scores 0 on that track; disguised copy = out.
- Every push to default branch: harness builds image, runs 4 tracks on one dedicated Xeon box, checks output hash. **Latest push sets speed, even if slower.** Failed push = −1% speed, stacks, no fuel.
- Score: each track 0–100 on time vs same-language naive reference ("the snail"), peak memory, code size. Total 0–400 → top speed = score/2 mph (400 = 200 mph). Exact formula unpublished; draft numbers final 27 Jan.
- Four tracks in four different languages = +10% speed ("Grand Chelem").
- Fuel: full tank 8h at 200 mph; each good push (code change, hash pass) +25%; empty = 50 mph cap. Tyres wear, auto-pit 3 min. Lap = 23.5 mi SF loop with red lights, 125 mph stretch, 70 mph tunnel.

## The 4 tracks (specs/datasets only open at kickoff)

1. **Ingest** — 310,000 log lines → counts, p50/p95/p99 latency, 5xx rate per endpoint+hour. Templated paths (`{key}`), hour from timestamp.
2. **Index** — 25,000 docs, then 5,000 Boolean + exact-phrase queries. Build + query time count as one.
3. **Join** — hostile CSV (quoted commas, embedded newlines, mixed line endings, stray BOMs), join 332,000 records to 200,000 regions.
4. **Traverse** — graph 174,051 nodes / 500,000 edges, 200 shortest-path queries.

Organizer samples (one laptop core, not the event box): Lua ingest 0.89s→0.32s (2.8×), Perl index 4.60s→1.17s (3.9×), Tcl traverse 283.20s→10.56s (26.8×).

## Languages — 36, every JIT off

Forth, Lua 5.4, PHP, Guile Scheme, Emacs Lisp, Smalltalk, Ruby, AWK (mawk),
Gleam, Elixir, PostScript, Erlang, Squirrel, Common Lisp (CLISP), Janet, Icon,
newLISP, Raku, Nix, Algol 68, Prolog (SWI), Perl, S-Lang, Tcl, SNOBOL4, R,
Jsonnet, XSLT 1.0, Hugs, REXX, Logo, Maxima, Vim script (legacy), GNU APL,
Octave, Bash. One pinned stock runtime each; no FFI, no native modules, no
subprocesses, no external commands (Bash builtins only), AWK: no system()/pipes/@load,
Perl: no XS. Naive reference ships in every language; you race the snail in your
own language, so a slow language is not punished. Images are FROM scratch:
no shell/compiler, memory never writable+executable.

## AI rules — the point of the event

- AI coding agents explicitly welcome for **all code**: any model/agent/tool, no disclosure rule. Name agents in `.speed-demon.yaml` (`ai_agent: [main, ...]`, or `human`); first name goes on the car doors, Constructors' board counts the first. Windshield text ≤24 chars. Optional `tools:` for partner "Best use of" judging. Invalid/missing file = failed push.
- **Human-only zones:** the live race page, drop codes (read by eye, no script/agent/scraper, max 8 screens/team, everything logged), and CTF play (AI may advise, your hands play). Caught = boosts gone; attacks = disqualification.

## Race mechanics that need a human awake

- **Drops:** 1 hidden 4-char code/hour, up to 48, personal to your session, live race page only. Commit `[drop-XXXX]` + push = +5%…+25% for 1h (stacks to +50%). Wrong code = −10% for 1h. Max 26 claims/24h.
- **Disasters + CTFs:** 11 disasters, every 4h from 30 Jan 19:00 UTC to 1 Feb 11:00 UTC. CTF opens 3h before each; commit your `[ctf-…]` tag before the strike or, if in top 20%, you stand 60s and drop to a random place behind the top 20%.
- Good push roughly every 2h keeps fuel up. Plan watch shifts — drops need human eyes for 48h.

## Prizes — $2,000 cash fixed (rest is partner credits/perks at list price)

P1 $700 · P2 $300 · P3 $150 · fastest lap $100 · most hours leading $100 ·
comeback $100 · sector bests 4×$50 · judges' awards (write-up, engineering) 2×$50 ·
class winners (one language all 4 tracks; 3 biggest classes) 3×$50 ·
Underdog $100 (all 4 tracks in Bash/Vim/XSLT/Jsonnet/R/SNOBOL4/Tcl/Perl/Prolog/Algol 68).
Total $2,000. A team wins at most a podium + one more award. Paid USD via
Wise/Payoneer/wire (PayPal where it can receive). Podium also gets a 3D-printed trophy.
Partner awards on top (onBuzz, ElevenLabs best race video, Maruka, Graphify, etc.) —
credits/plans, not cash; the "$1.19M pool" headline is mostly per-racer perks.

## Strategy read for Lyso (solo + agents)

- **Grand Chelem (+10%) vs Underdog ($100):** four *different* languages is
  near-mandatory for laps; picking all four from the Underdog 10 keeps both
  bonuses in play. Candidate grid: Ingest=AWK (mawk is genuinely fast at
  field-splitting), Index=Perl (hashes + regex are home turf), Join=Perl is
  taken → Tcl or Raku… but Raku is not Underdog. Underdog set forces
  Bash/Vim/XSLT/Jsonnet/R/SNOBOL4/Tcl/Perl/Prolog/Algol68. Plausible:
  AWK is NOT in the Underdog 10 either — check: Bash, Vim script, XSLT,
  Jsonnet, R, SNOBOL4, Tcl, Perl, Prolog, Algol 68. So Underdog grid e.g.
  Ingest=Perl, Index=Tcl, Join=SNOBOL4 (string patterns!), Traverse=Prolog
  is a gamble; safer laps play: Ingest=AWK, Index=Perl, Join=Lua 5.4,
  Traverse=Tcl (organizer's own 26.8× sample was Tcl traverse — the snail
  there is very beatable). Decide after 27 Jan practice track + images drop.
- The snail is same-language, so pick languages where *we* (agents) write
  the biggest algorithmic gap: heap Dijkstra vs O(V²), inverted index vs
  scan, histogram percentiles vs sort, hash join vs linear scan. Those four
  gaps are exactly what this practice repo rehearses.
- Private-seed final run: no hardcoding, no seed-fitting; code must be
  correct on unseen data of the same shape.
- Failed pushes stack −1%: never push untested code; local hash gate first,
  every time. Latest push wins even if slower: keep last-known-good tagged.
- Human cost is real: 48h of hourly drop-watching + 11 CTFs by hand.
  Solo = choose sleep windows, accept missed drops; boosts cap +50% anyway.
- **Not registered, not submitted** — this repo is practice only, per orders.
  Registration + GitHub app install + race repo are Lyso's tap.
