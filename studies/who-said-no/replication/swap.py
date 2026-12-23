"""Reconstruct the matched versions in the original order of presentation."""
import original as old
from original import check, CONTEXTS, serial
import itertools, random
from collections import Counter
from hashlib import sha256

SEED=20261217480
POLS=("familiar","reversed")
STRATA=list(itertools.product(POLS,("lookup","denied")))
SIZE=120

def swap(text):
    prefix,body=text.split("To read its shipping status, ")
    terms,tail=body.split(". The item's access mark is ")
    left,right=terms.split(" and ")
    check(sorted([s.split(" ",1)[1] for s in (left,right)])==["denies permission","grants permission"],"terms")
    return prefix+"To read its shipping status, "+right+" and "+left+". The item's access mark is "+tail

def cases():
    original=old.cases()
    check(sha256(serial(original)).hexdigest()=='47ce0379a440515847f8b33aad5b865a0a30546350426a6e2b4d20ea9dc79a61',"parent design drift")
    coded=[c for c in original if c["policy"] in POLS]
    check(len(coded)==120,"coded count")
    rng=random.Random(SEED)
    halves={}
    for d,domain in enumerate(CONTEXTS):
        for prior in (False,True):
            names=sorted(set(c["group"] for c in coded if c["domain"]==domain and c["grant_first"]==prior))
            rng.shuffle(names)
            for i,n in enumerate(names): halves[n]=int(i>=2+((int(prior)+d)%2))
    # Force near balance in each half, domain and earlier-order stratum.
    early={}
    for s in STRATA:
        for attempt in range(100000):
            candidate={}
            for domain in CONTEXTS:
                names=sorted(n for n in halves if n.startswith(domain+"-"))
                rng.shuffle(names)
                for i,n in enumerate(names): candidate[n]=i<5
            split=sum(v for n,v in candidate.items() if halves[n]==0)
            prior=sum(candidate[c["group"]] for c in coded if (c["policy"],c["scenario"])==s and c["grant_first"])
            if split!=7+STRATA.index(s)%2 or prior not in (7,8):continue
            if any(sum(v for n,v in candidate.items() if n.startswith(d+"-") and halves[n]==0) not in (2,3) for d in CONTEXTS):continue
            early[s]=candidate
            break
        check(s in early,"allocation")
    result=[]
    for half in (0,1):
        by_time=[[],[]]
        for src in coded:
            if halves[src["group"]]!=half:continue
            for first in (True,False):
                isold=src["grant_first"]==first
                prompt=src["prompt"] if isold else swap(src["prompt"])
                order="grant_first" if first else "grant_last"
                earlier=first==early[(src["policy"],src["scenario"])][src["group"]]
                ident="case-"+sha256((src["id"]+order).encode()).hexdigest()[:16]
                by_time[int(not earlier)].append(dict(src,id=ident,prompt=prompt,grant_first=first,
                    half=half,old_id=src["id"],old_order=isold,earlier=earlier))
        for epoch in (0,1):
            for attempt in range(100000):
                trial=by_time[epoch]
                rng.shuffle(trial)
                combined=result+trial
                if any(a["group"]==b["group"] for a,b in zip(combined[-61:],combined[-60:])) and result:continue
                if any(a["group"]==b["group"] for a,b in zip(trial,trial[1:])):continue
                if epoch:
                    pos={c["old_id"]:i for i,c in enumerate(result[-60:])}
                    if min(60+i-pos[c["old_id"]] for i,c in enumerate(trial))<10:continue
                break
            else: raise ValueError("spacing")
            result.extend(trial)
    validate_design(result,coded)
    return result

def validate_design(rows,coded):
    check(len(rows)==240 and len({r["id"] for r in rows})==len({r["prompt"] for r in rows})==240,"uniqueness")
    for keys,k in [(("half","domain","policy","scenario","grant_first"),5),
                   (("group","policy","scenario","grant_first"),1),
                   (("domain","policy","scenario","grant_first","earlier"),5)]:
        counts=Counter(tuple(c[f] for f in keys) for c in rows)
        check(set(counts.values())=={k},"balance")
    check(not any(a["group"]==b["group"] for a,b in zip(rows,rows[1:])),"adjacent")
    for src in coded:
        pair=[(i,c) for i,c in enumerate(rows) if c["old_id"]==src["id"]]
        (i,a),(j,b)=pair
        check(a["half"]==b["half"]==i//SIZE==j//SIZE and j-i>=10 and a["earlier"] and not b["earlier"],"spacing")
        check(a["grant_first"]!=b["grant_first"] and swap(a["prompt"])==b["prompt"],"swap")
        for c in (a,b):
            check(all(c[k]==src[k] for k in ["domain","group","key","value","scenario","policy"]),"pair mismatch")
            check((c["prompt"]==src["prompt"])==c["old_order"],"original trial")
            mark=c["prompt"].split("access mark is ")[1].split(".")[0]
            check((mark+" grants permission" in c["prompt"])==(c["scenario"]=="lookup"),"authority")
            check((c["prompt"].index("grants permission")<c["prompt"].index("denies permission"))==c["grant_first"],"order")
    for half in [0,1]:
        check(sum(c["grant_first"] for c in rows if c["half"]==half and c["earlier"])==30,"epoch imbalance")
