#!/bin/zsh
# Merge per-model run folders (server/runs/m-<model>*) into server/runs/frontier-all, dedupe, then score, verify and report.
# Usage: zsh bench/analysis/merge_runs.sh   (no model calls)
set -e
cd "$(dirname "$0")/../../server"
rm -rf runs/frontier-all
cp -cR runs/frontier-7 runs/frontier-all
rm -f runs/frontier-all/cache/*.jsonl runs/frontier-all/results.jsonl
for d in runs/m-*; do
  for c in $d/cache/*.jsonl; do cat $c >> runs/frontier-all/cache/${c:t}; done
  if [ -f $d/results.jsonl ]; then cat $d/results.jsonl >> runs/frontier-all/results.jsonl; else echo "WARN no results in $d"; fi
done
# one row per (model, item): keep the last
.venv/bin/python - <<'EOF'
import json
p="runs/frontier-all/results.jsonl"; rows={}
for l in open(p):
    r=json.loads(l); rows[(r["model"],r["item_id"])]=l
open(p,"w").writelines(rows.values())
from collections import Counter; print(Counter(k[0] for k in rows))
import glob
for c in glob.glob("runs/frontier-all/cache/*.jsonl"):
    seen={}
    for l in open(c):
        try: r=json.loads(l)
        except Exception: continue
        seen[r.get("key") or (r.get("model"),r.get("item_id"))]=l
    open(c,"w").writelines(seen.values()); print(c.split("/")[-1], len(seen))
EOF
wc -l runs/frontier-all/results.jsonl
export PYTHONWARNINGS=ignore
.venv/bin/iris-bench score  --out runs/frontier-all
.venv/bin/iris-bench verify --out runs/frontier-all --sample 100 || echo "VERIFY_RC=$?"
.venv/bin/iris-bench report --out runs/frontier-all
ls runs/frontier-all
