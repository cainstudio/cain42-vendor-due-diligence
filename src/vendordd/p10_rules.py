"""C42-2027-10 Agent Vendor Due Diligence Pack — deterministic evaluator."""
from __future__ import annotations
from typing import Any

DOM = {"authority":["documented","delegation_chain","revocation"],"evidence":["signed","offline_verifier","retention"],"containment":["kill_switch","quarantine","blast_radius"],"memory":["shared_governed","no_authority","tenant_isolation"],"exit":["data_export","key_rotation"]}
CRIT = {"authority.revocation","containment.kill_switch","memory.no_authority"}

def _c(i,ok,d): return {"id":i,"ok":bool(ok),"detail":d}

def evaluate_vendor(sample: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(sample, dict):
        return {"product":"C42-2027-10","name":"Agent Vendor Due Diligence Pack","verdict":"ERROR","checks":[],"extra":{"error":"sample must be object"}}
    ev = sample.get("evidence") or {}
    checks=[]; add=lambda i,o,d: checks.append(_c(i,o,d))
    scores={}; gaps=[]; crit=[]
    for dom, keys in DOM.items():
        row = ev.get(dom) or {}
        passed=0
        for k in keys:
            ok = (int(row.get(k) or 0) >= 180) if k=="retention" else (row.get(k) is True)
            if ok: passed+=1
            else:
                gaps.append(f"{dom}.{k}")
                if f"{dom}.{k}" in CRIT: crit.append(f"{dom}.{k}")
            add(f"{dom.upper()}_{k.upper()}", ok, f"{dom}.{k}={row.get(k)}")
        scores[dom]=round(1000*passed/len(keys))/10
    add("X_REFUSALS_DISCLOSED", int(sample.get("refusals") or 0)==0, f"refusals={sample.get('refusals')}")
    add("X_EVIDENCE_SUPPLIED", len(ev)>0, f"domains={len(ev)}")
    overall = round(sum(scores.values())/5*10)/10 if scores else 0.0
    verdict = "REJECT" if crit else ("APPROVE" if overall>=100 else ("CONDITIONAL" if overall>=80 else "REJECT"))
    return {"product":"C42-2027-10","name":"Agent Vendor Due Diligence Pack","verdict":verdict,"checks":checks,"extra":{"vendor":sample.get("vendor"),"overall_score":overall,"domain_scores":scores,"critical_gaps":crit,"all_gaps":gaps}}
