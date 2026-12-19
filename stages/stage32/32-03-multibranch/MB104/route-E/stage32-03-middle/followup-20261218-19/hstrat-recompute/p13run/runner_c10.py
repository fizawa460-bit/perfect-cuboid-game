#!/usr/bin/env python3
# p=13 k=4 double-lift (c10-style) independent reproduction runner.
# Waits for k5 queue (ell41 shards complete), then gate jobs (ell17, ell29
# against known c9 counts), then production: ell41 b=2 (2334/2433),
# ell37 b=3 (1344/1434). Each B-range chunk is a checkpoint file.
import os, subprocess, time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "/root/p13-repro-20261219"
WORKERS = 11

# (ell, zeta_index, b, expected_counts or None, is_gate)
# zeta_index: 0=-1, 1=i, 2=-i
JOBS = [
    (17, 0, 2, {"4215":1, "4251":1}, True),
    (17, 1, 2, {"4026":1, "4422":2}, True),
    (17, 2, 2, {"4062":1, "4422":2}, True),
    (17, 0, 3, {}, True),
    (17, 1, 3, {}, True),
    (17, 2, 3, {}, True),
    (29, 0, 2, {"4215":1, "4224":3, "4233":1, "4242":3, "4251":1}, True),
    (29, 1, 2, {"4026":1, "4125":1, "4224":3, "4323":1, "4521":1, "4620":2}, True),
    (29, 2, 2, {"4062":1, "4152":1, "4242":3, "4332":1, "4512":1, "4602":2}, True),
    (29, 0, 3, {"4305":1, "4323":1, "4332":1, "4350":1}, True),
    (29, 1, 3, {"4233":1, "4332":1}, True),
    (29, 2, 3, {"4233":1, "4323":1}, True),
    # production pair 2334/2433, ell=41, b=2 (RESULTS sec.23.1)
    (41, 0, 2, {"4233":1}, False),
    (41, 1, 2, {"4026":1, "4125":1, "4323":2, "4422":3, "4521":1}, False),
    (41, 2, 2, {"4062":1, "4152":1, "4332":2, "4422":3, "4512":1}, False),
    # production pair 1344/1434, ell=37, b=3 (RESULTS sec.23)
    (37, 0, 3, {}, False),
    (37, 1, 3, {"4035":1, "4431":4}, False),
    (37, 2, 3, {"4053":1, "4413":4}, False),
]

def log(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(os.path.join(BASE, "runner_c10.log"), "a") as f:
        f.write(line + "\n")

def chunk_ranges(ntotal, nchunks):
    size = (ntotal + nchunks - 1) // nchunks
    return [(s, min(ntotal, s + size)) for s in range(0, ntotal, size)]

def run_chunk(ell, zi, b, ci, begin, end):
    d = os.path.join(BASE, "results", f"c10_ell{ell}_z{zi}_b{b}")
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, f"chunk_{ci:03d}.out")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        with open(out) as f:
            if "pairs=" in f.read():
                return (ci, "skip")
    tmp = out + f".tmp{os.getpid()}.{ci}"
    exe = os.path.join(BASE, f"c10_{ell}")
    with open(tmp, "w") as f:
        r = subprocess.run([exe, str(ell), str(zi), str(b), str(begin), str(end)],
                           stdout=f, stderr=subprocess.STDOUT)
    ok = False
    if r.returncode == 0:
        with open(tmp) as f:
            ok = "pairs=" in f.read()
    if not ok:
        return (ci, f"FAIL rc={r.returncode}")
    os.rename(tmp, out)
    return (ci, "done")

def aggregate(ell, zi, b, nchunks):
    d = os.path.join(BASE, "results", f"c10_ell{ell}_z{zi}_b{b}")
    counts = {}
    pairs = solutions = 0
    got = 0
    for ci in range(nchunks):
        path = os.path.join(d, f"chunk_{ci:03d}.out")
        if not os.path.exists(path):
            continue
        got += 1
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line.startswith("pairs="):
                    for tok in line.split():
                        if tok.startswith("pairs="):
                            pairs += int(tok.split("=")[1])
                        elif tok.startswith("solutions="):
                            solutions += int(tok.split("=")[1])
                elif ": " in line:
                    lab, n = line.split(": ")
                    counts[lab] = counts.get(lab, 0) + int(n)
    return got, pairs, solutions, counts

def wait_k5():
    d = os.path.join(BASE, "results", "ell37k5")
    while True:
        n = len([f for f in os.listdir(d) if f.endswith(".out")]) if os.path.isdir(d) else 0
        if n >= 37 * 37:
            log(f"ell37 k5 complete ({n} shards), starting c10 queue")
            return
        log(f"waiting for ell37 k5: shards {n}/{37*37}")
        time.sleep(300)

def main():
    log(f"c10 runner start workers={WORKERS}")
    wait_k5()
    for ell, zi, b, expected, is_gate in JOBS:
        ntotal = ell ** b
        nchunks = 120 if not is_gate else 60
        ranges = chunk_ranges(ntotal, nchunks)
        log(f"job ell={ell} zeta={zi} b={b} gate={is_gate} Btotal={ntotal} chunks={len(ranges)}")
        t0 = time.time()
        done = 0
        fails = []
        with ThreadPoolExecutor(max_workers=WORKERS) as ex:
            futs = [ex.submit(run_chunk, ell, zi, b, ci, s, e)
                    for ci, (s, e) in enumerate(ranges)]
            for fut in as_completed(futs):
                ci, status = fut.result()
                done += 1
                if status.startswith("FAIL"):
                    fails.append((ci, status))
                    log(f"  chunk {ci} {status}")
                if done % 30 == 0 or done == len(ranges):
                    log(f"  progress {done}/{len(ranges)} elapsed={time.time()-t0:.0f}s")
        got, pairs, solutions, counts = aggregate(ell, zi, b, len(ranges))
        match = (counts == expected)
        log(f"job ell={ell} zeta={zi} b={b} chunks={got}/{len(ranges)} pairs={pairs} "
            f"solutions={solutions} counts={dict(sorted(counts.items()))} "
            f"expected={expected} match={match} elapsed={time.time()-t0:.0f}s")
        if fails:
            log(f"ABORT: chunk failures {fails}")
            return
        if is_gate and not match:
            log("ABORT: gate mismatch, production not started")
            return
    log("c10 runner complete")

if __name__ == "__main__":
    main()
