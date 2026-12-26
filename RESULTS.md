# Practice benchmark results

Median of 3 runs, this machine (Perl 5.38.2, gawk 5.2.1), practice scale, seed 42.
Ingest at full official count (310,000 lines); other tracks scaled down (see harness/gen.py).
Every fast output sha256-identical to its naive snail.

| Track | Naive | Fast | Speedup | Score |
|---|---|---|---|---|
| ingest | 1.153s | 0.5746s | 2.01x | 48.5 |
| index | 9.1295s | 0.1824s | 50.05x | 96.9 |
| join | 2.7365s | 0.135s | 20.27x | 100 |
| traverse | 7.1939s | 0.5659s | 12.71x | 93.9 |

AWK ingest variant (local gawk; race runtime is mawk): 1.9749s, 0.58x vs Perl snail, same hash.

**Total practice score 339.3/400 = 169.7 mph** (practice formula in harness/bench.py; official formula unpublished, final 27 Jan 2027).
