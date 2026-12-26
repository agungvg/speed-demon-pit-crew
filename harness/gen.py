#!/usr/bin/env python3
"""Deterministic practice-data generators for the 4 Speed Demon II tracks.
Practice data only -- invented here, NOT race data, NOT the 2027 specs.
Scales: tiny (tests), practice (default bench), full (official-size counts).
"""
import argparse, csv, io, os, random, sys

SCALES = {
    "tiny":     dict(log=2000,   docs=300,   queries=60,   records=1500,  regions=60,    nodes=400,    edges=1200,   paths=12),
    "practice": dict(log=310000, docs=5000,  queries=1000, records=60000, regions=1200,  nodes=3000,   edges=9000,   paths=20),
    "full":     dict(log=310000, docs=25000, queries=5000, records=332000,regions=200000,nodes=174051, edges=500000, paths=200),
}
ENDPOINTS = ["/v2/invoices/count","/mobile/v4/exports/{key}/return-labels","/beta/saved-searches/{slug}/resend",
 "/v1/users/{id}","/v1/orders/{id}/items","/health","/v3/search","/v2/payments/{id}/refund",
 "/api/feed","/api/notifications","/v1/reports/{slug}","/checkout/confirm"]
METHODS = ["GET","GET","GET","POST","POST","PUT","DELETE"]
_BASE = ("alpha bravo cache delta engine falcon gate harbor index join kernel latency memory "
 "node oracle packet query race sector signal stream table token tunnel vector window "
 "bridge cable diesel ember fjord granite island jungle kettle lagoon magnet "
 "nectar onyx pioneer quartz ridge solar tundra umbra velvet walnut xenon yellow zephyr").split()
WORDS = [f"{w}{i}" for w in _BASE for i in range(40)]  # ~2,200-term vocabulary

def gen_ingest(rng, n, out):
    with open(out, "w") as f:
        for i in range(n):
            h = rng.randrange(24); ep = rng.choice(ENDPOINTS)
            status = rng.choice([200]*78 + [201]*6 + [404]*8 + [500]*5 + [502]*3)
            lat = int(rng.lognormvariate(4.2, 0.9)) + 1
            f.write(f"2027-01-29T{h:02d}:{rng.randrange(60):02d}:{rng.randrange(60):02d}.{rng.randrange(1000000):06d}Z "
                    f"{rng.choice(METHODS)} {ep} {status} {lat}\n")

def gen_index(rng, ndocs, nq, docs_out, q_out):
    docs = []
    with open(docs_out, "w") as f:
        for d in range(ndocs):
            words = [rng.choice(WORDS) for _ in range(rng.randrange(12, 40))]
            docs.append(words)
            f.write(f"{d}\t{' '.join(words)}\n")
    with open(q_out, "w") as f:
        for _ in range(nq):
            kind = rng.choice(["AND","AND","OR","PHRASE"])
            if rng.random() < 0.7:  # sample terms that co-occur / are adjacent
                doc = rng.choice(docs); i = rng.randrange(len(doc) - 1)
                a, b = doc[i], doc[i + 1]
            else:
                a, b = rng.choice(WORDS), rng.choice(WORDS)
            f.write(f"{kind} {a} {b}\n")

def gen_join(rng, nrec, nreg, rec_out, reg_out):
    with open(reg_out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["region_id","name"])
        for r in range(nreg):
            w.writerow([r, f"Region-{r:05d}"])
    notes = ["plain note", 'has, comma', 'say "hi" twice ""ok""', "line one\nline two",
             'mixed, "quoted"\nand newline', "", "trailing space ", "semi;colon"]
    with open(rec_out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")
        w.writerow(["id","region_id","amount","note"])
        for i in range(nrec):
            w.writerow([i, rng.randrange(nreg), rng.randrange(1, 1000), rng.choice(notes)])

def gen_traverse(rng, nnodes, nedges, npaths, edges_out, q_out):
    seen = set(); edges = []
    # spanning chain first so the graph is connected
    for v in range(1, nnodes):
        u = rng.randrange(v); w = rng.randrange(1, 50)
        edges.append((u, v, w)); seen.add((min(u,v), max(u,v)))
    while len(edges) < nedges:
        u, v = rng.randrange(nnodes), rng.randrange(nnodes)
        if u == v: continue
        k = (min(u,v), max(u,v))
        if k in seen: continue
        seen.add(k); edges.append((u, v, rng.randrange(1, 50)))
    with open(edges_out, "w") as f:
        f.write(f"{nnodes} {len(edges)}\n")
        for u, v, w in edges: f.write(f"{u} {v} {w}\n")
    with open(q_out, "w") as f:
        for _ in range(npaths):
            f.write(f"{rng.randrange(nnodes)} {rng.randrange(nnodes)}\n")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--scale", default="practice", choices=SCALES)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "data"))
    ap.add_argument("--seed", type=int, default=42); a = ap.parse_args()
    s = SCALES[a.scale]; rng = random.Random(a.seed); os.makedirs(a.out, exist_ok=True)
    gen_ingest(rng, s["log"], f"{a.out}/requests.log")
    gen_index(rng, s["docs"], s["queries"], f"{a.out}/docs.tsv", f"{a.out}/queries.txt")
    gen_join(rng, s["records"], s["regions"], f"{a.out}/records.csv", f"{a.out}/regions.csv")
    gen_traverse(rng, s["nodes"], s["edges"], s["paths"], f"{a.out}/edges.txt", f"{a.out}/paths.txt")
    print(f"generated scale={a.scale} seed={a.seed} -> {a.out} {s}")

if __name__ == "__main__": main()
