"""Runner: 2-parallel Singular, nice 10, per-job cap, skip finished.

usage: python3 run_jobs.py <dir> <jobs.txt> [cap_seconds] [parallel]
- <dir>/<name>.out exists -> skip (checkpoint/resume: rerun same command)
- writes <name>.tmp then renames to .out; appends final line "time N"
- cap-hit jobs get .out with partial output + "time <cap>" and a CAP-HIT line
  appended by this runner, so tally can count them as cap-no-verdict.
"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

d, jobs_file = sys.argv[1], sys.argv[2]
cap = int(sys.argv[3]) if len(sys.argv) > 3 else 600
par = int(sys.argv[4]) if len(sys.argv) > 4 else 2
names = [l.strip() for l in open(os.path.join(d, jobs_file)) if l.strip()]
todo = [n for n in names if not os.path.exists(os.path.join(d, n + ".out"))]
print(f"{len(names)} jobs, {len(names)-len(todo)} done (skip), {len(todo)} to run, cap {cap}s, parallel {par}", flush=True)

def one(n):
    sing = os.path.join(d, n + ".sing")
    tmp = os.path.join(d, n + ".tmp")
    out = os.path.join(d, n + ".out")
    t0 = time.time()
    try:
        r = subprocess.run(["nice", "-n", "10", "timeout", "-k", "10", str(cap),
                            "Singular", "-q", sing],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           timeout=cap + 60)
        body = "\n".join(l for l in r.stdout.splitlines() if "redefining" not in l)
        capped = r.returncode in (124, 137)
    except subprocess.TimeoutExpired as e:
        body = (e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        capped = True
    dt = int(time.time() - t0)
    with open(tmp, "w") as f:
        f.write(body + "\n")
        if capped:
            f.write("CAP-HIT\n")
        f.write(f"time {dt}\n")
    os.rename(tmp, out)
    return n, dt, capped

done = 0
with ThreadPoolExecutor(max_workers=par) as ex:
    for n, dt, capped in ex.map(one, todo):
        done += 1
        if done % 200 == 0 or capped:
            print(f"[{done}/{len(todo)}] {n} time {dt}{' CAP-HIT' if capped else ''}", flush=True)
print("ALL-DONE", flush=True)
