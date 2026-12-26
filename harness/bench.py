#!/usr/bin/env python3
"""Benchmark harness: median-of-N timing, output-hash equality gate,
peak child RSS, code bytes, and a transparent PRACTICE score.

The official scoring formula is not published (draft numbers, final
27 Jan 2027). Our practice score per track, 0-100:
  time   70 * min(1, log10(speedup))          (10x vs snail = full marks)
  memory 15 * min(1, naive_rss / fast_rss)
  size   15 * min(1, naive_bytes / fast_bytes)
Total 0-400, mph = total/2 -- mirroring the published shape only.
"""
import hashlib, json, math, os, resource, statistics, subprocess, sys, time

ROOT = os.path.join(os.path.dirname(__file__), "..")
TRACKS = {
    "ingest":   (["data/requests.log"], "Perl"),
    "index":    (["data/docs.tsv", "data/queries.txt"], "Perl"),
    "join":     (["data/records.csv", "data/regions.csv"], "Perl"),
    "traverse": (["data/edges.txt", "data/paths.txt"], "Perl"),
}
EXTRA = {"ingest-awk": ("ingest", ["awk", "-f", "tracks/ingest/fast.awk", "data/requests.log"])}

def run(cmd, cwd):
    t0 = time.perf_counter()
    p = subprocess.run(cmd, cwd=cwd, capture_output=True)
    dt = time.perf_counter() - t0
    rss_kb = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    if p.returncode != 0:
        raise RuntimeError(f"{cmd} failed: {p.stderr.decode()[:500]}")
    return dt, hashlib.sha256(p.stdout).hexdigest(), len(p.stdout), rss_kb

def bench(cmd, cwd, reps):
    times, hashes, out_len, rss = [], set(), 0, 0
    for _ in range(reps):
        dt, h, out_len, rss = run(cmd, cwd)
        times.append(dt); hashes.add(h)
    assert len(hashes) == 1, f"nondeterministic output: {cmd}"
    return dict(median_s=round(statistics.median(times), 4),
                runs_s=[round(t, 4) for t in times],
                sha256=hashes.pop(), out_bytes=out_len, peak_rss_kb=rss)

def practice_score(speedup, mem_ratio, size_ratio):
    return round(70 * min(1, math.log10(max(speedup, 1))) +
                 15 * min(1, mem_ratio) + 15 * min(1, size_ratio), 1)

def main():
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    results = {}
    for track, (args, lang) in TRACKS.items():
        entry = {"language": lang}
        for variant in ("naive", "fast"):
            path = f"tracks/{track}/{variant}.pl"
            entry[variant] = bench(["perl", path] + args, ROOT, reps)
            entry[variant]["code_bytes"] = os.path.getsize(os.path.join(ROOT, path))
        assert entry["naive"]["sha256"] == entry["fast"]["sha256"], \
            f"HASH MISMATCH {track}: naive != fast"
        entry["hash_match"] = True
        entry["speedup"] = round(entry["naive"]["median_s"] / entry["fast"]["median_s"], 2)
        entry["score"] = practice_score(
            entry["speedup"],
            entry["naive"]["peak_rss_kb"] / max(entry["fast"]["peak_rss_kb"], 1),
            entry["naive"]["code_bytes"] / entry["fast"]["code_bytes"])
        results[track] = entry
        print(f"{track:9s} naive {entry['naive']['median_s']:8.3f}s  "
              f"fast {entry['fast']['median_s']:8.3f}s  {entry['speedup']:6.2f}x  "
              f"score {entry['score']}  hash OK", flush=True)
    for name, (track, cmd) in EXTRA.items():
        r = bench(cmd, ROOT, reps)
        assert r["sha256"] == results[track]["naive"]["sha256"], f"HASH MISMATCH {name}"
        r["code_bytes"] = os.path.getsize(os.path.join(ROOT, cmd[2]))
        r["speedup_vs_naive"] = round(results[track]["naive"]["median_s"] / r["median_s"], 2)
        results[name] = r
        print(f"{name:9s} fast  {r['median_s']:8.3f}s  {r['speedup_vs_naive']:6.2f}x  hash OK", flush=True)
    total = round(sum(results[t]["score"] for t in TRACKS), 1)
    results["_total"] = {"score": total, "mph": round(total / 2, 1), "reps": reps}
    print(f"TOTAL practice score {total}/400 = {total/2:.1f} mph (practice formula, not official)", flush=True)
    with open(os.path.join(ROOT, "results.json"), "w") as f:
        json.dump(results, f, indent=2)
    return results

if __name__ == "__main__":
    main()
