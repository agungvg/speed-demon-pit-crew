# Ingest FAST in AWK (race runtime: mawk; no system(), no pipes, no @load).
# Same output contract as naive.pl / fast.pl. Histogram percentiles.
{
  hour = substr($1, 1, 13); key = hour " " $3
  n[key]++; if ($4 >= 500) err[key]++
  hist[key SUBSEP $5]++
  if (!((key SUBSEP $5) in seen)) { seen[key SUBSEP $5] = 1; vals[key] = vals[key] " " $5 }
}
END {
  # collect + sort keys (insertion sort: group count is small)
  nk = 0; for (k in n) keys[++nk] = k
  for (i = 2; i <= nk; i++) { t = keys[i]; j = i - 1
    while (j >= 1 && keys[j] > t) { keys[j+1] = keys[j]; j-- } keys[j+1] = t }
  for (ki = 1; ki <= nk; ki++) {
    k = keys[ki]; m = split(vals[k], v, " ")
    for (i = 2; i <= m; i++) { t = v[i] + 0; j = i - 1
      while (j >= 1 && v[j] + 0 > t) { v[j+1] = v[j]; j-- } v[j+1] = t }
    w50 = int(0.50 * n[k] + 0.999999); w95 = int(0.95 * n[k] + 0.999999); w99 = int(0.99 * n[k] + 0.999999)
    cum = 0; p50 = p95 = p99 = 0
    for (i = 1; i <= m; i++) { cum += hist[k SUBSEP v[i]]
      if (!p50 && cum >= w50) p50 = v[i]
      if (!p95 && cum >= w95) p95 = v[i]
      if (!p99 && cum >= w99) p99 = v[i] }
    printf "%s %d %d %d %d %.4f\n", k, n[k], p50, p95, p99, err[k] / n[k]
  }
}
