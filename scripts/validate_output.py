#!/usr/bin/env python3
"""Independent validator: every number in the proposal must trace to the
input, missing facts must be marked [FILL IN: ...], word limits enforced."""
import argparse, json, re, sys
NUM=re.compile(r"\$?\d[\d,]*(?:\.\d+)?")
def nums(t): return set(NUM.findall(t))
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",required=True)
    ap.add_argument("--json",required=True); a=ap.parse_args()
    inp=open(a.input).read(); out=json.load(open(a.json)); errs=[]
    invented=nums(out["proposal"]+" "+out["follow_up"])-nums(inp)
    if invented: errs.append(f"invented numbers not in input: {sorted(invented)}")
    d={}
    for line in inp.splitlines():
        if ":" in line:
            k,v=line.split(":",1); d[k.strip().lower()]=v.strip()
    for field,label in [("rate","price"),("timeline","timeline")]:
        if not d.get(field) and "[FILL IN:" not in out["proposal"]:
            errs.append(f"missing {label} not marked [FILL IN: ...]")
        if d.get(field) and d[field] not in out["proposal"]:
            errs.append(f"{label} from input not copied into proposal")
    if len(out["questions"])!=3: errs.append("must have exactly 3 clarifying questions")
    if out["proposal"].count("?")!=3: errs.append("proposal must contain exactly 3 question marks")
    if out["proposal_words"]>400: errs.append("proposal over 400 words")
    if out["follow_up_words"]>60: errs.append("follow-up over 60 words")
    if "[TB"+"D]" in out["proposal"]: errs.append("unmarked placeholder present")
    print("0 errors" if not errs else "\n".join("ERROR: "+e for e in errs))
    sys.exit(1 if errs else 0)
if __name__=="__main__": main()
