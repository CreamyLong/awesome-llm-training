# 贡献指南

## 一条 PR 只做一件事

新增或修改 **一个** 条目，附证据链接。不做"顺手调整排序"。

## 收录门槛（必须全部满足）

1. **有明确起点**：要么声明"from scratch"并给架构，要么标明基座 checkpoint 的完整名称。
2. **有数据口径**：token 数、阶段切分、配比或数据清单三者至少给两个。
3. **有可执行资产**：训练代码仓库，或可复现的命令/配置（`train.sh`、YAML config、Megatron 参数）。
4. **有评测口径**：至少一个基准，写清 harness 与版本。
5. **有工程约束**：卡型、卡数、时长/FLOPs 至少给一项。
6. **可追溯**：论文/技术报告/模型卡/仓库，至少两个不同来源，且链接可直接访问。

只满足 1–2 的是 R1，按 README 规则不进主表。

## 字段规范

改 `data/recipes.yaml`，字段含义：

```yaml
- id: olmo-3                     # 小写短横线，稳定不改
  name: OLMo 3 / 3.1             # 展示名
  org: Ai2                       # 机构
  date: 2025-11                  # 首次公开年月
  type: [pretrain, posttrain]    # pretrain / posttrain / rl / data / infra
  base: from_scratch             # from_scratch 或基座全名
  params: 7B,32B                 # 总参数，多尺寸用逗号
  active_params: null            # MoE 激活参数
  tokens: 5.93T,5.50T            # 实际训练 token
  context: 65K                   # 最大上下文
  stages: [pretrain, midtrain, longctx, sft, dpo, rlvr]
  openness:                      # full / partial / none / unclear
    weights: full
    pretrain_corpus: full        # 全量可下载
    posttrain_data: full
    code: full
    configs: full
    logs: full
    checkpoints: full            # 中间 checkpoint
    rl_envs: none
    eval: full
  license:
    weights: Apache-2.0
    data: ODC-BY-1.0
    code: Apache-2.0
  compute: "未披露"               # 卡型×卡数×时长，或 "未披露"
  grade: R4                      # R0–R4
  links:
    paper: https://arxiv.org/pdf/2512.13961v1.pdf
    repo: https://github.com/allenai/OLMo-core
    hf: https://huggingface.co/allenai
  note: 一句话，写它为什么值得收，或有什么坑
```

- `openness` 四个取值：`full` 全量可下载/可执行；`partial` 部分或需申请；`none` 明确未放；`unclear` 声明了但找不到。**宁可标 unclear，不要猜。**
- `grade` 按 README 的 R0–R4 规则给，不确定时取低一级。
- `note` 不超过 60 个汉字，写事实不写评价。

## 审稿检查表

- [ ] 数字与论文/模型卡一致，且注明冲突口径（如 265.4B vs 266B）
- [ ] 链接可访问，优先一手来源（arXiv、官方 repo、HF 组织页）
- [ ] 许可按"权重/数据/代码"三分，不合并成一个
- [ ] 没有把"开放权重"写成"开源"
- [ ] compute 字段不是空的（实在没有就写"未披露"，不要留 null）
- [ ] 新增条目的 `id` 未与现有重复

## 排序规则

主表按 `grade` 降序，同级按 `date` 降序。不按 star 数排。

## 提交信息

```
add: <name> (<org>, <date>)
fix: <name> — <which field>
```

## 提交前本地跑一遍

```bash
pip3 install pyyaml
python3 scripts/render.py --check
python3 scripts/render.py --write   # 同时回写 README.md 与 README.zh-CN.md
```

校验会拦下：缺字段、id 重复、openness 取值非法、grade 不合法、compute 为空。

## 双语约定

条目只写一次（`data/recipes.yaml`），中英文表格由 `render.py` 分别渲染：

- `README.md` — English，表格表头 `Name / Org / Date / Scale / Openness / Grade`
- `README.zh-CN.md` — 中文，表头 `名称 / 机构 / 时间 / 规模 / 开放项 / 等级`

`note` 字段目前是中文单语；提交英文条目时写成中英混排也可接受，后续若拆成 `note_en` / `note_zh` 会在 CONTRIBUTING 里更新。

## English Summary

One entry per PR, with evidence links. An entry must ship all six deliverables (starting point, data spec, executable assets, eval harness, compute budget, traceable sources); otherwise it is R1 and stays out of the main table. Edit only `data/recipes.yaml`, then run `render.py --write` to regenerate both READMEs. Fields and the review checklist above apply unchanged.