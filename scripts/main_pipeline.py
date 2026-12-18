#!/usr/bin/env python3
"""Draft a scoped freelance proposal from a client message. Stdlib only.

Input: key: value lines (client_message, services, rate, timeline, exclusions).
Price and timeline are copied from the input only; absent facts become
[FILL IN: ...] markers. No number is ever invented.
"""
import argparse, json, re, sys

def parse(text):
    d={}
    for line in text.splitlines():
        if ":" in line and not line.startswith((" ","-")):
            k,v=line.split(":",1); d[k.strip().lower()]=v.strip()
    return d

def build(d):
    msg=d.get("client_message","").strip()
    services=[s.strip() for s in re.split(r"[;,]",d.get("services","")) if s.strip()]
    excl=[s.strip() for s in re.split(r"[;,]",d.get("exclusions","")) if s.strip()]
    rate=d.get("rate","").strip(); timeline=d.get("timeline","").strip()
    fill=[]
    price=rate if rate else "[FILL IN: your price for this scope]"
    if not rate: fill.append("price")
    when=timeline if timeline else "[FILL IN: your delivery timeline]"
    if not timeline: fill.append("timeline")
    if not excl:
        excl=["[FILL IN: anything not included, e.g. work outside the scope above]"]
        fill.append("exclusions")
    scope_in=services if services else ["[FILL IN: the services you are offering]"]
    if not services: fill.append("services")
    need=msg if msg else "[FILL IN: restate what the client asked for]"
    if not msg: fill.append("client_message")
    questions=[
        "What does a finished, approved result look like on your side?",
        "Are there source files, logins, or brand materials I should use?",
        "Who gives final approval, and is there a fixed launch date?",
    ]
    lines=["# Proposal draft","","## What you asked for","",need,"",
           "## Scope included",""]+[f"- {s}" for s in scope_in]+["",
           "## Scope not included",""]+[f"- {s}" for s in excl]+["",
           "## Price","",price,"","## Timeline","",when,"",
           "## Three clarifying questions",""]+[f"- {q}" for q in questions]+[""]
    proposal="\n".join(lines)
    follow=("Hi, thanks for the details. I have scoped the work above with "
            "price and timeline, plus three short questions so nothing is "
            "guessed. Happy to adjust the scope if anything is off.")
    return {"proposal":proposal,"follow_up":follow,"questions":questions,
            "scope_in":scope_in,"scope_out":excl,"fill_ins":fill,
            "proposal_words":len(proposal.split()),
            "follow_up_words":len(follow.split())}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",required=True)
    ap.add_argument("--json"); a=ap.parse_args()
    d=parse(open(a.input).read()); out=build(d)
    print(out["proposal"]); print("## Short follow-up message\n"); print(out["follow_up"])
    print(f"\nproposal_words={out['proposal_words']} follow_up_words={out['follow_up_words']} "
          f"scope_in={len(out['scope_in'])} scope_out={len(out['scope_out'])} "
          f"questions={len(out['questions'])} fill_ins={len(out['fill_ins'])}")
    if a.json: json.dump(out,open(a.json,"w"),indent=2)
if __name__=="__main__": main()
