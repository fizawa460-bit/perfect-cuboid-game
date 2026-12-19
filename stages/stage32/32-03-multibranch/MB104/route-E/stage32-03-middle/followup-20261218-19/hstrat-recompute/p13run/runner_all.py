#!/usr/bin/env python3
# Phase order: ell37 k5 (pairs 0345/0435, 1245/1425)
#           -> c10 gates + ell41 b2 (2334/2433) + ell37 b3 (1344/1434)
#           -> ell41 k5 (1335/1533)
# All phases checkpoint per shard/chunk and skip completed work on restart.
import os, subprocess, sys, time
BASE = "/root/p13-repro-20261219"
PHASES = [
    ["runner_k5.py", "37"],
    ["runner_c10.py"],
    ["runner_k5.py", "41"],
]
def log(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(os.path.join(BASE, "runner_all.log"), "a") as f:
        f.write(line + "\n")
log("all runner start")
for phase in PHASES:
    log(f"phase start: {' '.join(phase)}")
    r = subprocess.run([sys.executable, os.path.join(BASE, phase[0])] + phase[1:])
    log(f"phase done: {' '.join(phase)} rc={r.returncode}")
    if r.returncode != 0:
        log("ABORT: phase failed")
        sys.exit(r.returncode)
log("all runner complete")
