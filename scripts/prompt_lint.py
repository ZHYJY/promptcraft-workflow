"""Lightweight, offline prompt lint. Structural hints only; not a semantic evaluator."""
import argparse, json, re
from pathlib import Path

def lint(s):
    groups = {
        "outcome": r"目标|使命|成功|受众|实现|task|goal|outcome",
        "context": r"材料|背景|输入|数据|上下文|context|input",
        "method": r"步骤|方法|工作流|先|流程|method|workflow|step",
        "deliverable": r"交付|输出|格式|文件|output|deliverable|format",
        "verification": r"核验|验收|检查|验证|测试|verify|test|acceptance",
        "boundaries": r"限制|约束|不得|权限|未知|不能|constraint|permission|unknown"
    }
    present = {k:bool(re.search(v,s,re.I)) for k,v in groups.items()}
    placeholders = sorted(set(re.findall(r"\[[^\[\]\n]{1,80}\]|\{\{[^{}\n]{1,80}\}\}",s)))
    warnings = []
    if not s.strip(): warnings.append("Empty prompt")
    if len(s.strip()) > 12000: warnings.append("Long prompt: inspect redundant instructions")
    if placeholders: warnings.append("Check unresolved placeholders; they may be intentional")
    for phrase in ["保证100%成功","保证一定显著","编造文献","无需授权删除"]:
        if phrase in s: warnings.append("Review phrase in context: "+phrase)
    return {"check_type":"static-hints-only","signals":present,"missing_signals":[k for k,v in present.items() if not v],"placeholders":placeholders,"warnings":warnings,"disclaimer":"Signals are not semantic correctness. Short prompts may legitimately omit sections."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("prompt",type=Path)
    a=p.parse_args()
    print(json.dumps(lint(a.prompt.read_text(encoding="utf-8")),ensure_ascii=False,indent=2))
