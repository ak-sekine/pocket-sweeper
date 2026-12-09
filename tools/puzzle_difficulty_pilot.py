#!/usr/bin/env python3
"""Rule-bounded proof checker for the isolated Issue #49 pilot."""
from __future__ import annotations
import argparse,json,sys
from itertools import combinations
from pathlib import Path

SIZES={(8,10),(9,15),(10,20)}
ALLOWED={"intro":{1},"beginner":{1,2,4},"intermediate":{1,2,3,4},"advanced":{1,2,3,4,5},"expert":{1,2,3,4,5,6}}
LOWER={"intro":set(),"beginner":{1},"intermediate":{1,2,4},"advanced":{1,2,3,4},"expert":{1,2,3,4,5}}

def tf(p,n,k):
 x,y=p
 return [(x,y),(n-1-y,x),(n-1-x,n-1-y),(y,n-1-x),(n-1-x,y),(n-1-y,n-1-x),(x,n-1-y),(y,x)][k]
def key(ps): return ";".join(f"{x},{y}" for x,y in sorted(ps,key=lambda p:(p[1],p[0])))
def canon(p):
 n=p["width"]
 return min(key([tf(x,n,k) for x in p["mines"]])+"|"+key([tf(x,n,k) for x in p["initially_open"]]) for k in range(8))
def canon_mines(p):
 n=p["width"]
 return min(key([tf(x,n,k) for x in p["mines"]]) for k in range(8))
def numbers(p):
 n=p["width"]; mines={tuple(x) for x in p["mines"]}; out={}
 for y in range(n):
  for x in range(n):
   if (x,y) not in mines:
    out[(x,y)]=sum((xx,yy) in mines for xx in range(max(0,x-1),min(n,x+2)) for yy in range(max(0,y-1),min(n,y+2)) if (xx,yy)!=(x,y))
 return out
def constraints(p,revealed,known,nums):
 n=p["width"]; unknown={(x,y) for y in range(n) for x in range(n) if (x,y) not in revealed and (x,y) not in known}; out=[]
 for cell in sorted(revealed):
  x,y=cell; around={(xx,yy) for xx in range(max(0,x-1),min(n,x+2)) for yy in range(max(0,y-1),min(n,y+2))}
  cells=around&unknown
  if cells: out.append((cells,nums[cell]-len(around&known),cell))
 return out
def single(cs):
 safe=set(); mines=set(); why=[]
 for cells,rem,src in cs:
  if rem==0:safe|=cells;why.append((1,src,sorted(cells),"safe"))
  elif rem==len(cells):mines|=cells;why.append((1,src,sorted(cells),"mine"))
 return safe-mines,mines-safe,why
def subset(cs):
 safe=set();mines=set();why=[]
 for a,ar,asrc in cs:
  for b,br,bsrc in cs:
   if a<b:
    d=b-a;r=br-ar
    if d and r==0:safe|=d;why.append((2,(asrc,bsrc),sorted(d),"safe"))
    elif d and r==len(d):mines|=d;why.append((2,(asrc,bsrc),sorted(d),"mine"))
 return safe-mines,mines-safe,why
def partial(cs):
 safe=set();mines=set();why=[]
 for a,ar,asrc in cs:
  for b,br,bsrc in cs:
   if a==b:continue
   inter=a&b; ua=a-b; ub=b-a
   if not inter or not ua or not ub:continue
   lo=max(0,ar-len(ua),br-len(ub)); hi=min(len(inter),ar,br)
   # The same bounds constrain both exclusive parts: xUA=ar-xI, xUB=br-xI.
   def conclude(cells,low,high,src):
    if low==high==0:safe.update(cells);why.append((3,src,sorted(cells),"safe"))
    elif low==high==len(cells):mines.update(cells);why.append((3,src,sorted(cells),"mine"))
   conclude(inter,lo,hi,(asrc,bsrc,"intersection"))
   conclude(ua,ar-hi,ar-lo,(asrc,bsrc,"left-exclusive"))
   conclude(ub,br-hi,br-lo,(asrc,bsrc,"right-exclusive"))
 return safe-mines,mines-safe,why
def global_rule(p,revealed,known):
 n=p["width"]; unknown={(x,y) for y in range(n) for x in range(n) if (x,y) not in revealed and (x,y) not in known}; rem=p["mine_count"]-len(known)
 if rem==0:return unknown,set(),[(4,"global",sorted(unknown),"safe")]
 if rem==len(unknown):return set(),unknown,[(4,"global",sorted(unknown),"mine")]
 return set(),set(),[]
def candidate_group(cs,max_group):
 # Compare three distinct constraints whose unknown-cell graph is connected;
 # this prevents one unrelated constraint from manufacturing a level-5 move.
 for group in combinations(cs,3):
  sets=[x[0] for x in group]
  if sum(bool(sets[i]&sets[j]) for i in range(3) for j in range(i+1,3))<2:continue
  if len({frozenset(s) for s in sets}) != 3:continue
  union=set().union(*(x[0] for x in group))
  if len(union)>min(max_group,12):continue
  cells=sorted(union); models=[]
  for mask in range(1<<len(cells)):
   vals={c:(mask>>i)&1 for i,c in enumerate(cells)}
   if all(sum(vals[c] for c in a)==r for a,r,_ in group):models.append(vals)
  if not models:continue
  safe={c for c in cells if all(m[c]==0 for m in models)}; mines={c for c in cells if all(m[c]==1 for m in models)}
  if safe or mines:return safe,mines,[(5,tuple(x[2] for x in group),sorted(safe),"safe"),(5,tuple(x[2] for x in group),sorted(mines),"mine")]
 return set(),set(),[]
def expert_group(cs,unknown,remaining_mines,max_group):
 cells=sorted(unknown)
 if len(cells)>min(max_group,15):return set(),set(),[]
 models=[]
 for mask in range(1<<len(cells)):
  vals={c:(mask>>i)&1 for i,c in enumerate(cells)}
  if sum(vals.values())==remaining_mines and all(sum(vals[c] for c in a)==r for a,r,_ in cs):models.append(vals)
 if models:
  safe={c for c in cells if all(m[c]==0 for m in models)}; mines={c for c in cells if all(m[c]==1 for m in models)}
  if safe or mines:return safe,mines,[(6,'all-visible-constraints',sorted(safe),'safe'),(6,'all-visible-constraints',sorted(mines),'mine')]
 return set(),set(),[]
def apply_opening(p,revealed,cells,nums):
 # This is the ROM's post-input opening behavior: a newly opened zero expands
 # through adjacent zeros and their safe neighbors.  Initial masks are loaded
 # verbatim; only cells newly proved safe use this closure.
 mines={tuple(x) for x in p["mines"]}; n=p["width"]; todo=list(cells); seen=set()
 while todo:
  cell=todo.pop()
  if cell in seen or cell in revealed or cell in mines: continue
  seen.add(cell); revealed.add(cell)
  if nums.get(cell,1)==0:
   x,y=cell
   for yy in range(max(0,y-1),min(n,y+2)):
    for xx in range(max(0,x-1),min(n,x+2)):
     q=(xx,yy)
     if q not in mines and q not in seen: todo.append(q)
def run(p,allowed):
 nums=numbers(p); revealed={tuple(x) for x in p["initially_open"]};known=set();log=[];target={(x,y) for y in range(p["height"]) for x in range(p["width"])}-{tuple(x) for x in p["mines"]}
 for _ in range(p["width"]*p["height"]*4):
  if revealed==target:return {"status":"pass","steps":len(log),"log":log}
  cs=constraints(p,revealed,known,nums); opts=[]
  if 1 in allowed:opts.append(single(cs))
  if 2 in allowed:opts.append(subset(cs))
  if 3 in allowed:opts.append(partial(cs))
  if 4 in allowed:opts.append(global_rule(p,revealed,known))
  if 5 in allowed:opts.append(candidate_group(cs,p.get("limits",{}).get("max_frontier_cells",12)))
  if 6 in allowed:
   unknown={(x,y) for y in range(p["height"]) for x in range(p["width"]) if (x,y) not in revealed and (x,y) not in known}
   opts.append(expert_group(cs,unknown,p["mine_count"]-len(known),p.get("limits",{}).get("max_frontier_cells",15)))
  made=False
  for safe,mines,why in opts:
   safe-=revealed|known;mines-=revealed
   if safe or mines:
    known|=mines;apply_opening(p,revealed,safe,nums);log.extend({"rule":w[0],"source":w[1],"cells":w[2],"kind":w[3]} for w in why);made=True;break
  if not made:return {"status":"stopped","steps":len(log),"log":log,"reason":"no permitted visible deduction"}
 return {"status":"unknown","steps":len(log),"log":log,"reason":"step bound"}
def validate(ps):
 assert len(ps)==15 and len({canon(p) for p in ps})==15
 for d in ALLOWED:
  q=[p for p in ps if p["difficulty"]==d];assert len(q)==3 and {p["width"] for p in q}=={8,9,10}
 for p in ps:
  n=p["width"];assert (n,p["mine_count"]) in SIZES
  mines={tuple(x) for x in p["mines"]};opened={tuple(x) for x in p["initially_open"]}
  assert len(mines)==p["mine_count"] and len(opened)==len(p["initially_open"]) and not mines&opened
  assert all(0<=x<n and 0<=y<n for x,y in mines|opened)
  expected={1,6} if p["difficulty"]=="expert" else ALLOWED[p["difficulty"]]
  assert set(p["required_rules"])==expected

def infer_difficulty(p):
 # Derive the tier from actual rule-bounded runs, never from the puzzle id.
 for name in ("expert", "advanced", "intermediate", "beginner", "intro"):
  allowed=ALLOWED[name]
  if run(p,allowed)["status"]!="pass": continue
  if name!="intro" and run(p,LOWER[name])["status"]!="stopped": continue
  if name!="intro":
   exclusions=sum(run(p,allowed-{rule})["status"]=="stopped" for rule in allowed)
   if exclusions<2: continue
  return name
 return None

def validate_production_deck(ps):
 if len(ps)!=50: raise AssertionError("production deck must contain exactly 50 puzzles")
 if len({canon(p) for p in ps}) != len(ps): raise AssertionError("symmetric duplicate")
 if len({canon_mines(p) for p in ps}) != len(ps): raise AssertionError("mine-layout duplicate")
 ranks=[infer_difficulty(p) for p in ps]
 if any(x is None for x in ranks): raise AssertionError("unclassified puzzle")
 expected=["intro"]*10+["beginner"]*10+["intermediate"]*10+["advanced"]*10+["expert"]*10
 if ranks != expected[:len(ranks)]: raise AssertionError(f"difficulty order mismatch: {ranks}")
 for start in range(0, 50, 10):
  sizes=[p["width"] for p in ps[start:start+10]]
  if sizes.count(8)!=2 or sizes.count(9)!=4 or sizes.count(10)!=4:
   raise AssertionError(f"tier {start//10}: expected 2 small, 4 medium, 4 large; got {sizes}")
 return ranks
def main(path):
 d=json.loads(Path(path).read_text(encoding="utf-8"));ps=d["puzzles"];validate(ps);reports=[];ok=True
 for p in ps:
  allowed=ALLOWED[p["difficulty"]];lower=run(p,LOWER[p["difficulty"]]);target=run(p,allowed)
  exclusions={str(rule):run(p,allowed-{rule}) for rule in sorted(allowed)}
  row={"id":p["id"],"difficulty":p["difficulty"],"size":p["width"],"mine_count":p["mine_count"],"lower":lower,"target":target,"exclusions":exclusions};reports.append(row)
  stopped=sum(x["status"]=="stopped" for x in exclusions.values())
  if target["status"]!="pass" or (p["difficulty"]!="intro" and lower["status"]!="stopped") or (p["difficulty"]!="intro" and stopped<2):ok=False
 print(json.dumps({"ok":ok,"count":len(reports),"results":reports},ensure_ascii=False,indent=2))
 return 0 if ok else 3
if __name__=="__main__":
 ap=argparse.ArgumentParser();ap.add_argument("json_path");raise SystemExit(main(ap.parse_args().json_path))
