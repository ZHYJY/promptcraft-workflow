"""Offline package integrity checks. No API requests or model evaluation."""
import json, re
from pathlib import Path

def check(root):
    root=Path(root)
    errors=[]
    s=(root/"SKILL.md").read_text(encoding="utf-8")
    m=re.search(r"^---\s*\nname: ([a-z0-9-]+)\n",s)
    if not m or m.group(1)!=root.name: errors.append("name/folder mismatch")
    d=re.search(r'^description: "(.+)"$',s,re.M)
    if not d or len(d.group(1))>1024: errors.append("description invalid")
    for ref in re.findall(r"`((?:references|assets|scripts)/[^`]+)`",s):
        if not (root/ref).is_file(): errors.append("missing reference: "+ref)
    router=(root/"references/router.md").read_text(encoding="utf-8")
    for ref in re.findall(r"`(domains/[^`]+)`",router):
        if not (root/"references"/ref).is_file(): errors.append("missing route: "+ref)
    cases=json.loads((root/"evals/cases.json").read_text(encoding="utf-8"))["cases"]
    ids=[c["id"] for c in cases]
    if len(ids)!=len(set(ids)): errors.append("duplicate case id")
    domains={p.stem for p in (root/"references/domains").glob("*.md")}
    for c in cases:
        if c["primary_domain"] not in domains: errors.append("unknown domain: "+str(c["id"]))
        if not c["prompt"] or not c["assertions"]: errors.append("empty test case")
        if c["status"]!="not-run": errors.append("unexpected shipped eval status")
    if {c["primary_domain"] for c in cases}!=domains: errors.append("incomplete domain coverage")
    triggers=json.loads((root/"evals/trigger-cases.json").read_text(encoding="utf-8"))
    if {t["should_trigger"] for t in triggers}!={True,False}: errors.append("trigger tests not balanced")
    schema=json.loads((root/"assets/prompt-package.schema.json").read_text(encoding="utf-8"))
    if set(schema["properties"]["primary_domain"]["enum"])!=domains: errors.append("schema domains mismatch")
    return {"static_integrity":"PASS" if not errors else "FAIL","errors":errors,"domain_modules":len(domains),"regression_cases":len(cases),"trigger_cases":len(triggers),"model_evaluation":"not-run"}

if __name__=="__main__":
    result=check(Path(__file__).resolve().parents[1])
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(bool(result["errors"]))
