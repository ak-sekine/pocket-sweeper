#!/usr/bin/env python3
"""Validate the isolated Issue #49 twelve-puzzle difficulty pilot."""
import json,sys
from pathlib import Path
SIZES={(8,10),(9,15),(10,20)}
def tf(p,n,k):
 x,y=p
 return [(x,y),(n-1-y,x),(n-1-x,n-1-y),(y,n-1-x),(n-1-x,y),(n-1-y,n-1-x),(x,n-1-y),(y,x)][k]
def key(ps): return ";".join(f"{x},{y}" for x,y in sorted(ps,key=lambda p:(p[1],p[0])))
def canon(p):
 n=p["width"]
 return min(key([tf(x,n,k) for x in p["mines"]])+"|"+key([tf(x,n,k) for x in p["initially_open"]]) for k in range(8))
def main(path):
 d=json.loads(Path(path).read_text(encoding="utf-8")); ps=d.get("puzzles",[])
 assert d.get("schema")=="puzzle-difficulty-pilot-v1" and len(ps)==12
 seen=set()
 for p in ps:
  n=p["width"]; assert (n,p["mine_count"]) in SIZES
  assert len(p["mines"])==p["mine_count"] and len({tuple(x) for x in p["mines"]})==p["mine_count"]
  assert len({tuple(x) for x in p["initially_open"]})==len(p["initially_open"])
  assert not set(map(tuple,p["mines"])) & set(map(tuple,p["initially_open"]))
  assert all(0<=x<n and 0<=y<n for x,y in p["mines"]+p["initially_open"])
  assert p["difficulty"] in ("intro","beginner","intermediate","advanced")
  assert canon(p) not in seen; seen.add(canon(p))
 print(f"validated {len(ps)} pilot puzzles; symmetry duplicates: 0")
if __name__=="__main__": main(sys.argv[1])
