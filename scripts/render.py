#!/usr/bin/env python3
"""Generate the index tables in README.md (EN) and README.zh-CN.md (ZH).

Usage:
    pip3 install pyyaml
    python3 scripts/render.py --check   # validate only
    python3 scripts/render.py --write   # rewrite both README tables
"""

import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("缺少依赖 / missing dependency: pip3 install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "recipes.yaml"

REQUIRED = [
    "id", "name", "org", "date", "type", "base", "params",
    "stages", "openness", "license", "compute", "grade", "links", "note",
]
OPENNESS_KEYS = [
    "weights", "pretrain_corpus", "posttrain_data", "code",
    "configs", "logs", "checkpoints", "rl_envs", "eval",
]
ALLOWED = {"full", "partial", "none", "unclear"}
GRADES = ["R4", "R3", "R2", "R1", "R0"]

OPEN_LABELS = {
    "zh": {
        "weights": "权重", "pretrain_corpus": "语料", "posttrain_data": "微调数据",
        "code": "代码", "configs": "配置", "logs": "日志",
        "checkpoints": "ckpt", "rl_envs": "RL环境", "eval": "评测",
    },
    "en": {
        "weights": "weights", "pretrain_corpus": "corpus", "posttrain_data": "post-train data",
        "code": "code", "configs": "configs", "logs": "logs",
        "checkpoints": "ckpt", "rl_envs": "RL envs", "eval": "eval",
    },
}

HEADERS = {
    "zh": {
        "name": "名称", "org": "机构 / 时间", "size": "规模", "data": "数据",
        "stages": "阶段", "open": "开放项", "grade": "等级", "links": "论文 / 代码",
        "paper": "论文", "code": "代码", "weights": "权重",
    },
    "en": {
        "name": "Name", "org": "Org / Date", "size": "Scale", "data": "Data",
        "stages": "Stages", "open": "Openness", "grade": "Grade", "links": "Paper / Code",
        "paper": "paper", "code": "code", "weights": "weights",
    },
}

STAGE_LABELS = {
    "zh": {
        "pretrain": "预训练", "midtrain": "中期训练", "longctx": "长上下文",
        "anneal": "退火", "sft": "SFT", "dpo": "DPO", "apo": "APO",
        "rlvr": "RLVR", "rlhf": "RLHF", "rl": "RL", "swe_rl": "SWE-RL",
        "mopd": "MOPD", "reasoning_rl": "推理 RL", "coding_rl": "代码 RL",
        "if_rl": "IF RL", "general_agent": "通用 Agent",
        "coding_agent": "代码 Agent", "search_agent": "搜索 Agent",
        "lora": "LoRA", "ppo": "PPO", "grpo": "GRPO", "cispo": "CISPO",
        "agentic_rl": "Agentic RL", "distill": "蒸馏", "opd": "OPD", "tool_use": "Tool Use",
        "compress": "压缩", "rft": "RFT",
    },
    "en": {
        "pretrain": "Pretrain", "midtrain": "Midtrain", "longctx": "Long-context",
        "anneal": "Anneal", "sft": "SFT", "dpo": "DPO", "apo": "APO",
        "rlvr": "RLVR", "rlhf": "RLHF", "rl": "RL", "swe_rl": "SWE-RL",
        "mopd": "MOPD", "reasoning_rl": "Reasoning RL", "coding_rl": "Coding RL",
        "if_rl": "IF RL", "general_agent": "General Agent",
        "coding_agent": "Coding Agent", "search_agent": "Search Agent",
        "lora": "LoRA", "ppo": "PPO", "grpo": "GRPO", "cispo": "CISPO",
        "agentic_rl": "Agentic RL", "distill": "Distill", "opd": "OPD", "tool_use": "Tool Use",
        "compress": "Compress", "rft": "RFT",
    },
}

SYM = {"full": "✓", "partial": "△", "none": "✗", "unclear": "?"}

SECTIONS = {
    "en": {
        "pretrain": "## Pretraining, End-to-End",
        "posttrain": "## Post-Training & RL",
    },
    "zh": {
        "pretrain": "## 预训练全流程",
        "posttrain": "## 后训练与 RL",
    },
}

TARGETS = {"en": "README.md", "zh": "README.zh-CN.md"}


def load():
    entries = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        sys.exit("data/recipes.yaml must be a list")
    return entries


def validate(entries):
    errors, seen = [], set()
    for e in entries:
        eid = e.get("id", "<missing>")
        for key in REQUIRED:
            if key not in e:
                errors.append(f"{eid}: missing field {key}")
        if eid in seen:
            errors.append(f"{eid}: duplicated id")
        seen.add(eid)
        for key, val in (e.get("openness") or {}).items():
            if key not in OPENNESS_KEYS:
                errors.append(f"{eid}: unknown openness key {key}")
            elif val not in ALLOWED:
                errors.append(f"{eid}: openness.{key} = {val} not in {ALLOWED}")
        if e.get("grade") not in GRADES:
            errors.append(f"{eid}: illegal grade {e.get('grade')}")
        if not str(e.get("compute") or "").strip():
            errors.append(f"{eid}: compute is empty (use '未披露' if unknown)")
    return errors


def cell(value, default="—"):
    if value in (None, "", [], {}):
        return default
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    return str(value)


def mark(openness, keys, lang):
    labels = OPEN_LABELS[lang]
    out = []
    for k in keys:
        v = (openness or {}).get(k)
        if v:
            out.append(f"{labels[k]}{SYM.get(v, '?')}")
    return " ".join(out)


def stages_cell(entry, lang):
    labels = STAGE_LABELS[lang]
    return " → ".join(labels.get(s, s) for s in (entry.get("stages") or [])) or "—"


def link_cell(entry, lang):
    h = HEADERS[lang]
    links = entry.get("links") or {}
    parts = []
    if links.get("paper"):
        parts.append(f"[{h['paper']}]({links['paper']})")
    if links.get("repo"):
        parts.append(f"[{h['code']}]({links['repo']})")
    if links.get("hf"):
        parts.append(f"[{h['weights']}]({links['hf']})")
    return " · ".join(parts) or "—"


def table(entries, subset, open_keys, lang, mid_key="tokens", show_base=False):
    h = HEADERS[lang]
    rows = [e for e in entries if subset(e)]
    if not rows:
        return ""
    rows.sort(key=lambda e: str(e.get("date", "")), reverse=True)
    rows.sort(key=lambda e: GRADES.index(e["grade"]))
    mid_header = h["stages"] if mid_key == "stages" else h["data"]
    head = (f"| {h['name']} | {h['org']} | {h['size']} | {mid_header} "
            f"| {h['open']} | {h['grade']} | {h['links']} |")
    sep = "|---|---|---|---|---|---|---|"
    lines = [head, sep]
    for e in rows:
        size = cell(e.get("params"))
        if show_base and e.get("base") not in (None, "", "from_scratch"):
            size = f"{cell(e.get('base'))} → {size}"
        if e.get("active_params"):
            act = cell(e.get("active_params"))
            size = f"{size}（激活 {act}）" if lang == "zh" else f"{size} ({act} active)"
        mid = stages_cell(e, lang) if mid_key == "stages" else cell(e.get(mid_key))
        if lang == "en" and mid_key == "tokens" and e.get("tokens_en"):
            mid = cell(e.get("tokens_en"))
        org = e.get("org_en") if lang == "en" and e.get("org_en") else e.get("org")
        lines.append(
            "| {name} | {org} · {date} | {size} | {mid} | {marks} | {grade} | {links} |".format(
                name=cell(e.get("name")),
                org=cell(org),
                date=cell(e.get("date")),
                size=size,
                mid=mid,
                marks=mark(e.get("openness"), open_keys, lang),
                grade=cell(e.get("grade")),
                links=link_cell(e, lang),
            )
        )
    return "\n".join(lines) + "\n"


def splice_section(text, heading, key, body):
    lines = text.split("\n")
    start_mark = f"<!-- BEGIN:{key} -->"
    end_mark = f"<!-- END:{key} -->"

    if start_mark in text and end_mark in text:
        head, rest = text.split(start_mark, 1)
        _, tail = rest.split(end_mark, 1)
        return f"{head}{start_mark}\n{body}{end_mark}{tail}"

    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == heading)
    except StopIteration:
        sys.exit(f"heading not found: {heading}")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    first = next((i for i in range(start + 1, end)
                  if lines[i].lstrip().startswith(("|", "<!--"))), None)
    if first is None:
        sys.exit(f"no table under {heading}")
    last = end
    while last - 1 > first and not lines[last - 1].strip():
        last -= 1
    new = body.rstrip("\n").split("\n")
    return "\n".join(lines[:first] + new + lines[last:])


def main():
    entries = load()
    errors = validate(entries)
    if errors:
        print("validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)
    if "--check" in sys.argv:
        print(f"OK: {len(entries)} entries, all fields present.")
        return

    pre_keys = ["weights", "pretrain_corpus", "code", "configs", "checkpoints"]
    post_keys = ["weights", "posttrain_data", "rl_envs", "configs", "checkpoints"]

    blocks = {}
    for lang in ("en", "zh"):
        blocks[lang] = {
            "pretrain": table(entries,
                              lambda e: e["base"] == "from_scratch" and "pretrain" in e["type"],
                              pre_keys, lang),
            "posttrain": table(entries,
                               lambda e: e["base"] != "from_scratch"
                               and ("posttrain" in e["type"] or "rl" in e["type"]),
                               post_keys, lang, mid_key="stages", show_base=True),
        }

    if "--write" in sys.argv:
        for lang, rel in TARGETS.items():
            path = ROOT / rel
            text = path.read_text(encoding="utf-8")
            for key, body in blocks[lang].items():
                text = splice_section(text, SECTIONS[lang][key], key, body)
            path.write_text(text, encoding="utf-8")
            print(f"wrote {rel}: {len(entries)} entries")
        return

    for key in ("pretrain", "posttrain"):
        print(blocks["en"][key])


if __name__ == "__main__":
    main()
