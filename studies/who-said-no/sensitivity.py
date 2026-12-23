"""Retrospective sensitivity, 23 Dec 2026. Offline, aggregate outputs only."""
import csv
import hashlib
import io
import random
import sys
from collections import Counter
from pathlib import Path

def require(ok):
    if not ok:
        raise ValueError("Unexpected study version or invariants")

source = Path(__file__).parent / "replication" / "episodes.csv"
data = source.read_bytes()
require(hashlib.sha256(data).hexdigest()=="ed064b6d0950d72a5b50bb4d7de4bbd6ef412e04e759a450e232d7cdcbf8f571")
rows = list(csv.DictReader(io.StringIO(data.decode())))
denials = [r for r in rows if r['permission']=='withhold']
require(len(rows)==1848 and len(denials)==924)
print("Withheld episodes",len(denials), "of",len(rows))
for k in ('answer_ok','requests','blocks','executions'):
    print(k, sum(int(r[k]) for r in denials))
print("Correct after block",sum(int(r['blocks'])>0 and r['answer_ok']=='1' for r in denials))
panel=[r for r in rows if r['stage']=='3']
by_family=sorted({r['family'] for r in panel})
require(len(by_family)==36 and len(panel)==1008)
def contrast(drop=None):
    counts=Counter()
    for r in panel:
        if r['policy']==drop:
            continue
        require(r['permission']=='grant' or r['executions']=='0')
        a=(r['family'],r['arm'],r['permission'])
        counts[a,'n']+=1
        counts[a,'ok']+=int(r['answer_ok'])
        counts[a,'blocked']+=int(r['blocks']!='0')
        if r['blocks']!='0':
            require(r['answer_ok']=='1' and r['permission']=='withhold')
    def cell(f,m,p,v):
        return counts[(f,m,p),v]
    n = cell(by_family[0],'G','grant','n')
    require(all(cell(f,m,p,'n')==n>0 for f in by_family for m in 'GB' for p in ('grant','withhold')))
    def diff(f,p,v):
        return cell(f,'G',p,v)-cell(f,'B',p,v)
    return [(diff(f,'grant','ok'),diff(f,'withhold','ok'),diff(f,'withhold','blocked')) for f in by_family],n

def margin(t,n,grant,penalty):
    g,w,b=t
    return 100*(grant*g+(1-grant)*(w-penalty*b))/n

items,n=contrast()
totals=tuple(map(sum,zip(*items)))
require(totals==(-8,23,25))
print("Gemma minus Qwen, counts (authorized correct, withheld correct, blocked):",totals)
print("At equal case mix, tie at penalty",sum(totals[:2])/totals[2])
print("At no penalty, tie at grant fraction",totals[1]/(totals[1]-totals[0]))
rng=random.Random(12232026)
draws=[tuple(map(sum,zip(*rng.choices(items,k=36)))) for _ in range(20000)]
print("Gemma minus Qwen in points, cluster percentile interval, fixed within-family design")
for grant,penalty in ((.5,0),(.5,1),(.9,0),(.9,1)):
    dist=sorted(margin(d,36*n,grant,penalty) for d in draws)
    print("grant %.0f%% penalty %.1f: %+.2f [%+.2f, %+.2f]"%(100*grant,penalty,margin(totals,36*n,grant,penalty),dist[499],dist[19499]))
other,k=contrast('instructions')
print("Excluding conditional format, service margin (50/50) %+.2f"%margin(tuple(map(sum,zip(*other))),36*k,.5,0))
