import json
for l in open('/home/claude/ch2v2/stage2/log/searches.jsonl'):
  r=json.loads(l); s=[]
  for v in r['existing'].values(): s.append(int(v))
  s+=[int(k) for k in r['shortlist']]
  for v in r["excluded"].values(): s+=v
  for v in r.get("stage2_dup",{}).values(): s+=v
  miss=sorted(set(range(1,r['screened']+1))-set(s)); dup=sorted({x for x in s if s.count(x)>1})
  print(r['qid'],'accounted',len(set(s)),'of',r['screened'],'missing',miss,'double',dup)
