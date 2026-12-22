#!/usr/bin/env python3
# p=13 k=5 independent reproduction runner (ell=37 then ell=41).
# Each shard (first two free digits) is one checkpoint file; existing valid
# shard files are skipped, so the job can stop and resume safely.
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "/root/p13-repro-20261219"
WORKERS = 11
JOBS = [(int(a), 5) for a in sys.argv[1:]] or [(37, 5), (41, 5)]  # ell list from argv

def shard_size(ell, k):
    # candidates ell^(p-k-1), shards ell^2
    return ell ** (13 - k - 1) // (ell * ell)

def valid(path, expect_tested):
    try:
        with open(path) as f:
            for line in f:
                if line.startswith("tested="):
                    return int(line.split()[0].split("=")[1]) == expect_tested
    except OSError:
        return False
    return False

def run_shard(ell, k, shard):
    d = os.path.join(BASE, "results", f"ell{ell}k{k}")
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, f"shard_{shard:04d}.out")
    expect = shard_size(ell, k)
    if valid(out, expect):
        return (ell, shard, "skip")
    tmp = out + f".tmp{os.getpid()}.{shard}"
    exe = os.path.join(BASE, f"lift{ell}")
    with open(tmp, "w") as f:
        r = subprocess.run([exe, "13", str(ell), str(k), str(shard), str(shard + 1)],
                           stdout=f, stderr=subprocess.STDOUT)
    if r.returncode != 0 or not valid(tmp, expect):
        return (ell, shard, f"FAIL rc={r.returncode}")
    os.rename(tmp, out)
    return (ell, shard, "done")

def main():
    log = open(os.path.join(BASE, "runner_k5.log"), "a", buffering=1)
    def say(msg):
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
        print(line, flush=True)
        log.write(line + "\n")
    say(f"runner start workers={WORKERS} jobs={JOBS}")
    for ell, k in JOBS:
        nshards = ell * ell
        say(f"ell={ell} k={k} shards={nshards} shard_size={shard_size(ell,k)}")
        done = 0
        t0 = time.time()
        with ThreadPoolExecutor(max_workers=WORKERS) as ex:
            futs = [ex.submit(run_shard, ell, k, s) for s in range(nshards)]
            for fut in as_completed(futs):
                e, s, status = fut.result()
                done += 1
                if status.startswith("FAIL"):
                    say(f"ell={e} shard={s} {status}")
                if done % 50 == 0 or done == nshards:
                    say(f"ell={ell} progress {done}/{nshards} elapsed={time.time()-t0:.0f}s")
        say(f"ell={ell} k={k} ALL SHARDS DONE elapsed={time.time()-t0:.0f}s")
    say("runner complete")

if __name__ == "__main__":
    main()
