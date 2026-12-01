#!/usr/bin/env python3
"""Read-only SHIFT-SPEC §6 release preflight for Test 10 and later."""
import argparse, copy, json, re
from collections import Counter, defaultdict
from pathlib import Path

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def problems(pack, source):
    errs=[]
    exam=pack.get("testId", "")
    if not re.fullmatch(r"test-\d{2,3}",exam) or int(exam.split("-")[-1])<10:
        return ["This scoped gate applies only to Test 10 and later."]
    qs=[q for q in pack["questions"] if q["part"]==7]
    membership=defaultdict(list)
    for q in qs:membership[q.get("groupId")].append(q["number"])
    if sorted(q["number"] for q in qs)!=list(range(147,201)):
        errs.append("Part 7 items must cover Q147–Q200 exactly once.")
    count=Counter()
    runtime=[g for g in pack["groups"] if g["part"]==7]
    if set(membership)!={g["id"] for g in runtime} or len(runtime)!=len(membership):
        errs.append("Group IDs must resolve one-to-one to the Part 7 inventory.")
    for rg in runtime:
        k=rg["id"]
        if not re.fullmatch(r"[a-zA-Z0-9_-]+",k):
            errs.append(f"{k}: invalid group ID.");continue
        f=source/exam/"groups"/k/"group.json"
        if not f.is_file():
            errs.append(f"{k}: missing source group.");continue
        g=read(f); n=g.get("documentCount")
        if rg.get("documentCount")!=n or type(n) is not int or n not in (1,2,3):
            errs.append(f"{k}: source/runtime documentCount differs or is invalid.");continue
        count[n]+=1
        ints=sorted(membership[k])
        allowed=(147,175) if n==1 else (176,200)
        if not ints or ints!=list(range(ints[0],ints[-1]+1)) or not (allowed[0]<=ints[0]<=ints[-1]<=allowed[1]):
            errs.append(f"{k}: out-of-range/nonconsecutive membership {ints}.")
        if not ((2<=len(ints)<=4) if n==1 else len(ints)==5):
            errs.append(f"{k}: incorrect question count {len(ints)} for {n} documents.")
        docs=g.get("documents")
        if n==1 and docs is None:
            for l in ("passage","passageZh"):
                body=g.get(l,"")
                if not body.strip() or rg.get(l)!=body or re.search(r"(?im)^(?:document [2-3]|文件[二三23])\b",body):
                    errs.append(f"{k}: one physical source passage required ({l}).")
            continue
        if not isinstance(docs,list) or len(docs)!=n or not all(isinstance(x,dict) for x in docs):
            errs.append(f"{k}: needs {n} real structured bilingual documents.");continue
        if any(not isinstance(x.get("id"),str) or not x["id"].strip() for x in docs) or len({x["id"] for x in docs})!=n:
            errs.append(f"{k}: missing or duplicated document ID.")
        if rg.get("documents")!=docs:
            errs.append(f"{k}: issued documents don't match source and order.")
        for text,title in (("passage","title"),("passageZh","titleZh")):
            if any(not isinstance(x.get(text),str) or not x[text].strip()
                   or not isinstance(x.get(title),str) or not x[title].strip() for x in docs):
                errs.append(f"{k}: missing nonempty bilingual title/body {text}.");continue
            if len({x[text].strip() for x in docs})!=n:
                errs.append(f"{k}: repeated bodies {text}.")
            s=g.get(text,"").strip()
            if rg.get(text)!=g.get(text):
                errs.append(f"{k}: bilingual rendered text differs from source.")
            for doc in docs:
                headline,sep,after=s.partition("\n")
                if sep and headline.strip().casefold()==doc[title].strip().casefold():
                    s=after.lstrip()
                elif n>1:
                    errs.append(f"{k}: missing ordered heading in {text}.");break
                body=doc[text].strip()
                if not s.startswith(body) or s[len(body):] and not s[len(body):].startswith("\n"):
                    errs.append(f"{k}: structured body differs from rendered original in {text}.");break
                s=s[len(body):].lstrip()
            else:
                if s:errs.append(f"{k}: leftover content after final body in {text}.")
    if count!={1:10,2:2,3:3}:
        errs.append(f"Part 7 mix must be 10/2/3; observed {count[1]}/{count[2]}/{count[3]}.")
    return errs

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pack",required=True,type=Path);p.add_argument("--authoring",required=True,type=Path)
    p.add_argument("--negative",action="store_true")
    a=p.parse_args(); x=read(a.pack); errors=problems(x,a.authoring)
    if a.negative and not errors:
        broken=copy.deepcopy(x);g=next(r for r in broken["groups"] if r["part"]==7 and r["documentCount"]==2)
        g["documentCount"]=1
        if not problems(broken,a.authoring):errors.append("Negative: mislabeling double as single was not rejected.")
        broken=copy.deepcopy(x);g=next(r for r in broken["groups"] if r["part"]==7 and r["documentCount"]==3)
        g["documents"][0],g["documents"][1]=g["documents"][1],g["documents"][0]
        if not problems(broken,a.authoring):errors.append("Negative: changing three-doc order was not rejected.")
        broken=copy.deepcopy(x);q={r["number"]:r for r in broken["questions"]}
        q[147]["groupId"],q[176]["groupId"]=q[176]["groupId"],q[147]["groupId"]
        if not problems(broken,a.authoring):errors.append("Negative: cross-boundary item swap was not rejected.")
    print(json.dumps({"exam": x.get("testId"),"result":"fail" if errors else "pass","problems":errors},ensure_ascii=False,indent=2))
    return bool(errors)
if __name__=="__main__":
    raise SystemExit(main())
