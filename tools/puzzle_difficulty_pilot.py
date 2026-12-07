#!/usr/bin/env python3
"""Proof-oriented rule-bounded checker for the isolated Issue #49 pilot.

The mine map is used only to obtain the number revealed after a move and for
independent scoring. Rule decisions use visible numbers, revealed cells, known
mine facts, and the total mine count. A lower-rule stop is a real failure, not
a re-labelled success.
"""
from __future__ import annotations
import argparse,json,sys
from pathlib import Path

SIZES={(8,10),(9,15),(10,20)}
TARGET={"intro":(1,3),"beginner":(2,6),"intermediate":(3,10),"advanced":(5,14)}

def transform(p,n,k):
 x,y=p
 return [(x,y),(n-1-y,x),(n-1-x,n-1-y),(y,n-1-x),
         (n-1-x,y),(n-1-y,n-1-x),(x,n-1-y),(y,x)][k]
def key(ps): return ";".join(f"{x},{y}" for x,y in sorted(ps,key=lambda p:(p[1],p[0])))
def canon(p):
 n=p["width"]
 return min(key([transform(x,n,k) for x in p["mines"]])+"|"+
            key([transform(x,n,k) for x in p["initially_open"]]) for k in range(8))
def numbers(p):
 n=p["width"]; mines={tuple(x) for x in p["mines"]}; out={}
 for y in range(n):
  for x in range(n):
   if (x,y) in mines: continue
   out[(x,y)]=sum((xx,yy) in mines for xx in range(max(0,x-1),min(n,x+2))
                  for yy in range(max(0,y-1),min(n,y+2)) if (xx,yy)!=(x,y))
 return out
def constraints(p,revealed,known,numbers_map):
 n=p["width"]; unknown={(x,y) for y in range(n) for x in range(n)
                          if (x,y) not in revealed and (x,y) not in known}
 out=[]
 for cell in sorted(revealed):
  x,y=cell
  around={(xx,yy) for xx in range(max(0,x-1),min(n,x+2))
          for yy in range(max(0,y-1),min(n,y+2))}
  vars_=around & unknown
  if vars_:
   out.append((vars_,numbers_map[cell]-len(around & known),cell))
 return out
def single(constraints):
 safe=set(); mines=set(); why=[]
 for cells,rem,src in constraints:
  if rem==0: safe|=cells; why.append((1,src,sorted(cells),"safe"))
  elif rem==len(cells): mines|=cells; why.append((1,src,sorted(cells),"mine"))
 return safe-mines,mines-safe,why
def subset(constraints):
 safe=set(); mines=set(); why=[]
 for a,ar,asrc in constraints:
  for b,br,bsrc in constraints:
   if a<b:
    d=b-a; r=br-ar
    if d and r==0: safe|=d; why.append((2,(asrc,bsrc),sorted(d),"safe"))
    elif d and r==len(d): mines|=d; why.append((2,(asrc,bsrc),sorted(d),"mine"))
 return safe-mines,mines-safe,why
def partial(constraints):
 safe=set(); mines=set(); why=[]
 for a,ar,asrc in constraints:
  for b,br,bsrc in constraints:
   inter=a&b; ua=a-b; ub=b-a
   if not inter or not ua or not ub: continue
   # Bounds on the shared part from each non-contained constraint.
   lo=max(0,ar-len(ua),br-len(ub)); hi=min(len(inter),ar,br)
   if lo==hi==0: safe|=inter; why.append((3,(asrc,bsrc),sorted(inter),"safe"))
   elif lo==hi==len(inter): mines|=inter; why.append((3,(asrc,bsrc),sorted(inter),"mine"))
 return safe-mines,mines-safe,why
def global_rule(p,revealed,known):
 n=p["width"]; unknown={(x,y) for y in range(n) for x in range(n)
                          if (x,y) not in revealed and (x,y) not in known}
 rem=p["mine_count"]-len(known)
 if rem==0:return unknown,set(),[(4,"global",sorted(unknown),"safe")]
 if rem==len(unknown):return set(),unknown,[(4,"global",sorted(unknown),"mine")]
 return set(),set(),[]
def candidate_group(constraints,max_group):
 # Finite comparison only: enumerate a small union, never the whole board.
 groups=[]
 for a,ar,asrc in constraints:
  near=[(b,br,bsrc) for b,br,bsrc in constraints if b!=a and len(a|b)<=max_group]
  for b,br,bsrc in near:
   union=sorted(a|b)
   if len(union)<=max_group: groups.append((union,[(a,ar),(b,br)],(asrc,bsrc)))
 for cells,cs,sources in groups:
  if len(cells)>12: continue
  models=[]
  for mask in range(1<<len(cells)):
   vals={c:(mask>>i)&1 for i,c in enumerate(cells)}
   if all(sum(vals[c] for c in group)==rem for group,rem in cs): models.append(vals)
  if not models: continue
  safe={c for c in cells if all(m[c]==0 for m in models)}
  mines={c for c in cells if all(m[c]==1 for m in models)}
  if safe or mines:
   return safe,mines,[(5,sources,sorted(safe or mines),"safe" if safe else "mine")]
 return set(),set(),[]
def run(p,max_rule):
 nums=numbers(p); revealed={tuple(x) for x in p["initially_open"]}; known=set(); log=[]
 target={(x,y) for y in range(p["height"]) for x in range(p["width"])}
 target-=set(tuple(x) for x in p["mines"])
 for _ in range(p["width"]*p["height"]*4):
  if revealed==target:return {"status":"pass","steps":len(log),"log":log}
  cs=constraints(p,revealed,known,nums)
  options=[]
  if max_rule>=1: options.append(single(cs))
  if max_rule>=2: options.append(subset(cs))
  if max_rule>=3: options.append(partial(cs))
  if max_rule>=4: options.append(global_rule(p,revealed,known))
  if max_rule>=5: options.append(candidate_group(cs,p.get("limits",{}).get("max_frontier_cells",12)))
  made=False
  for safe,mines,why in options:
   safe-=revealed|known; mines-=revealed
   if safe or mines:
    known|=mines; revealed|=safe
    log.extend([{"rule":w[0],"source":w[1],"cells":w[2],"kind":w[3]} for w in why])
    made=True; break
  if not made:return {"status":"stopped","steps":len(log),"log":log,"reason":"no permitted visible deduction"}
 return {"status":"unknown","steps":len(log),"log":log,"reason":"step bound"}
def main(path):
 d=json.loads(Path(path).read_text(encoding="utf-8")); ps=d.get("puzzles",[])
 assert d.get("schema")=="puzzle-difficulty-pilot-v1" and len(ps)==12
 assert len({canon(p) for p in ps})==12
 reports=[]; ok=True
 for p in ps:
  target_rule=TARGET[p["difficulty"]][0]
  lower=run(p,max(1,target_rule-1)); result=run(p,target_rule)
  row={"id":p["id"],"difficulty":p["difficulty"],"size":p["width"],"mine_count":p["mine_count"],
       "lower_rule_status":lower["status"],"target_status":result["status"],
       "lower_steps":lower["steps"],"target_steps":result["steps"],
       "proof":result["log"]}
  reports.append(row)
  if result["status"]!="pass" or (p["difficulty"]!="intro" and lower["status"]=="pass"): ok=False
 print(json.dumps({"ok":ok,"count":len(reports),"results":reports},ensure_ascii=False,indent=2))
 return 0 if ok else 3
if __name__=="__main__":
 ap=argparse.ArgumentParser(); ap.add_argument("json_path"); raise SystemExit(main(ap.parse_args().json_path))
