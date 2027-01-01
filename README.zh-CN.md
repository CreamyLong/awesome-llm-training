# Awesome LLM Training Recipes ｜ 大模型训练配方

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Recipes](https://img.shields.io/badge/recipes-24-informational)](data/recipes.yaml)

> 只收「**开放且可复现**」的大模型训练配方：数据配比、训练配置、代码与算力预算——而不是榜单名次。
>
> Open and reproducible training recipes, not leaderboards.

[English](README.md) · **简体中文**

## 目录

- [什么算「配方」](#什么算配方)
- [分级：R0–R4](#分级r0r4)
- [预训练全流程](#预训练全流程)
- [后训练与 RL](#后训练与-rl)
- [组件与工具箱](#组件与工具箱)
- [已知的坑](#已知的坑)
- [参与贡献](#参与贡献)
- [许可](#许可)

## 什么算「配方」

一条完整配方由六项交付物构成，缺一项就降级。

| # | 交付物 | 缺失后果 |
|---|---|---|
| 1 | 起始 checkpoint，或「从零」声明 + 架构 | 无法确定实验边界 |
| 2 | 数据：来源、配比、token 数、许可 | 无法重建分布，指标不可解释 |
| 3 | 训练配置：超参、并行策略、精度（BF16/FP8/FP4）、阶段切分 | 只能猜 |
| 4 | 代码：训练入口、数据管线、后训练脚本 | 无法执行 |
| 5 | 评测：harness、版本、去污染方式 | 数字无法对齐 |
| 6 | 工程约束：卡型、卡数、时长、成本 | 无法判断自己跑不跑得起 |

**第 6 项最常被省略，却最决定成败。** 一份只写「我们在 25T token 上训练」却不给卡数和时长的报告，本质上是宣传材料。

## 分级：R0–R4

| 等级 | 含义 | 典型代表 |
|---|---|---|
| **R0** | 仅权重，或权重 + 少量推理说明 | Llama、Qwen、DeepSeek、Kimi、GLM、gpt-oss |
| **R1** | 只有配方文本：无代码、无数据、权重不明 | Rufus-Air、Maco-RL |
| **R2** | 权重 + 配方 + 数据或代码之一 | DCLM-7B |
| **R3** | 权重 + 数据 + 代码 + 配置，主要阶段可重跑 | Pythia、SmolLM3、INTELLECT-3、MiniMind、Tülu 3 |
| **R4** | R3 + 中间 checkpoint／日志 + 后训练与 RL 环境，端到端可复现 | OLMo 3、Apertus、Marin、K2-Horizon、Nemotron 3、MAP-Neo |

本仓库只收 **R2 及以上**。R0/R1 仅在方法本身不可替代时，以备注形式挂在相关条目下，不单独成条。

## 预训练全流程

覆盖 ① 语料 → ② 清洗去重 → ③ 配比合成 → ④ 训练引擎 → ⑤ 中期训练与长上下文 的完整链路。

| 名称 | 机构 / 时间 | 规模 | 数据 | 开放项 | 等级 | 论文 / 代码 |
|---|---|---|---|---|---|---|
| K2-Horizon | LLM360 · 2026-11 | 0.9B,3.7B,7B,32B,36B-A4B,375B-A23B（激活 4B,23B） | 22T | 权重✓ 语料✓ 代码✓ 配置✓ ckpt✓ | R4 | [论文](https://arxiv.org/pdf/2611.21003) · [代码](https://github.com/LLM360) · [权重](https://huggingface.co/LLM360) |
| Nemotron 3 Nano / Super / Ultra | NVIDIA · 2025-12 | 30B,120B,550B（激活 3B,12B,55B） | 20T,25T | 权重✓ 语料△ 代码✓ 配置✓ ckpt△ | R4 | [论文](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Super-Technical-Report.pdf) · [代码](https://github.com/NVIDIA-NeMo/Nemotron) · [权重](https://huggingface.co/nvidia) |
| OLMo 3 / 3.1 | Ai2 · 2025-11 | 7B,32B | 5.93T,5.50T | 权重✓ 语料✓ 代码✓ 配置✓ ckpt✓ | R4 | [论文](https://arxiv.org/pdf/2512.13961v1.pdf) · [代码](https://github.com/allenai/OLMo-core) · [权重](https://huggingface.co/allenai) |
| Apertus 1.0 / 1.5 | Swiss AI（ETH Zurich + EPFL） · 2025-09 | 8B,70B | 15T,19T,17T | 权重✓ 语料✓ 代码✓ 配置✓ ckpt✓ | R4 | [论文](https://arxiv.org/pdf/2509.14233) · [代码](https://github.com/swiss-ai) · [权重](https://huggingface.co/swiss-ai) |
| Marin 8B / 32B / 535B-A23B | Stanford CRFM · 2025-07 | 8B,32B,535B（激活 23B） | 18.75T | 权重✓ 语料△ 代码✓ 配置✓ ckpt✓ | R4 | [论文](https://marin.readthedocs.io/en/latest/reports/marin-8b-retro/) · [代码](https://github.com/marin-community/marin) · [权重](https://huggingface.co/marin-community) |
| MAP-Neo | M-A-P · 2024-05 | 7B | 4.5T | 权重✓ 语料✓ 代码✓ 配置✓ ckpt✓ | R4 | [论文](https://arxiv.org/abs/2405.19327) · [代码](https://github.com/multimodal-art-projection/MAP-NEO) · [权重](https://huggingface.co/m-a-p) |
| Prelude 9B | OpenEuroLLM · 2026-12 | 9B | 9.79T | 权重✓ 语料△ 代码✓ 配置✓ ckpt✓ | R3 | [论文](https://openeurollm.eu/blog/prelude-announcement) · [代码](https://github.com/OpenEuroLLM/oellm-autoexp) · [权重](https://huggingface.co/openeurollm/prelude-base) |
| Olmicro 275M–2.7B | Ai2 · 2026-11 | 275M,450M,810M,1.4B,2.7B | 423B–5.07T,5.27T | 权重✓ 语料△ 代码✓ 配置✓ ckpt✓ | R3 | [论文](https://allenai.org/papers/olmicro) · [代码](https://github.com/allenai/olmicro) · [权重](https://huggingface.co/allenai/olmicro-2.7b-base) |
| SmolLM3 | Hugging Face · 2025-07 | 3B | 11.2T | 权重✓ 语料✓ 代码✓ 配置✓ ckpt✓ | R3 | [论文](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) · [代码](https://github.com/huggingface/smollm) · [权重](https://huggingface.co/HuggingFaceTB) |
| MiniMind | 独立开发者（jingyaogong） · 2024-07 | 64M,198M（激活 64M） | 未披露 | 权重△ 语料△ 代码✓ 配置✓ ckpt△ | R3 | [代码](https://github.com/jingyaogong/minimind) |
| Pythia | EleutherAI · 2023-04 | 70M,160M,410M,1B,1.4B,2.8B,6.9B,12B | 300B | 权重✓ 语料✓ 代码✓ 配置✓ ckpt✓ | R3 | [论文](https://arxiv.org/abs/2304.01373) · [代码](https://github.com/EleutherAI/pythia) · [权重](https://huggingface.co/EleutherAI) |
| Nex N3-266B-Base | 上海创智学院（SII） · 2026-12 | 265.4B（激活 13.8B） | 15.4T,15.8T | 权重? 语料? 代码? 配置△ ckpt✗ | R2 | [代码](https://github.com/sii-nex/Nex-N3-266B-Base) |
| DCLM-7B | DataComp-LM · 2024-06 | 7B | 2.6T | 权重✓ 语料✓ 代码✓ 配置✓ ckpt✗ | R2 | [论文](https://arxiv.org/abs/2406.11794) · [代码](https://github.com/mlfoundations/dclm) · [权重](https://huggingface.co/mlfoundations) |

## 后训练与 RL

覆盖 ⑥ SFT → 偏好优化 → RLVR → Agent RL。基座可以是别人的（GLM-4.5-Air、Qwen3.5），但**阶段设计、数据、奖励与环境**必须公开。

| 名称 | 机构 / 时间 | 规模 | 阶段 | 开放项 | 等级 | 论文 / 代码 |
|---|---|---|---|---|---|---|
| FM-Pochi-32B | Fields Model Initiative · 2026-12 | allenai/Olmo-3.1-32B-Think → 32B | SFT → 蒸馏 → OPD | 权重✓ 微调数据△ RL环境✗ 配置✓ ckpt✓ | R3 | [论文](https://arxiv.org/abs/2612.17241) · [代码](https://github.com/fieldsmodelorg/AIMO-Proof-Pilot) · [权重](https://huggingface.co/fieldsmodelorg/FM-Pochi-32B-IMO26) |
| SmolSwarm-9B | Hugging Face · 2026-12 | Qwen/Qwen3.5-9B → 9B | 蒸馏 | 权重✓ 微调数据✓ RL环境✗ 配置✓ ckpt✗ | R3 | [论文](https://huggingface.co/blog/smolswarm) · [代码](https://github.com/huggingface/smol-swarm) · [权重](https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B) |
| Tucano 3 | 波恩大学 Polyglot · 2026-12 | Qwen3-0.6B/1.7B/4B-Base, Qwen3.6-35B-A3B → 0.49B,1.5B,3.77B,33.85B（激活 2.65B） | 中期训练 → 长上下文 → SFT → APO | 权重✓ 微调数据✓ RL环境✗ 配置✓ ckpt✗ | R3 | [论文](https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base) · [代码](https://github.com/Polygl0t/llm-foundry) · [权重](https://huggingface.co/collections/Polygl0t/tucano-3-base) |
| INTELLECT-3 | Prime Intellect · 2025-11 | GLM-4.5-Air-Base → 106B（激活 12B） | SFT → RL | 权重✓ 微调数据✓ RL环境✓ 配置✓ ckpt△ | R3 | [论文](https://arxiv.org/pdf/2512.16144) · [代码](https://github.com/PrimeIntellect-ai/prime-rl) · [权重](https://huggingface.co/PrimeIntellect) |
| Tülu 3 | Ai2 · 2024-11 | Llama 3.1 Base → 8B,70B,405B | SFT → DPO → RLVR | 权重✓ 微调数据✓ RL环境△ 配置✓ ckpt△ | R3 | [论文](https://arxiv.org/abs/2411.15124) · [代码](https://github.com/allenai/open-instruct) · [权重](https://huggingface.co/allenai) |
| MolmoWeb 2 | Ai2 · 2026-12 | Qwen3.5 → 4B,9B,27B | SFT → GRPO | 权重✓ 微调数据✓ RL环境△ 配置? ckpt△ | R2 | [论文](https://allenai.org/papers/molmoweb2) · [代码](https://github.com/allenai/molmoweb) · [权重](https://huggingface.co/allenai/molmoweb2_27B) |
| Jiwawa1.2-3B | 中科院理论物理所 等 · 2026-12 | Qwen/Qwen3.5-4B → 3.01B | 压缩 → SFT → RFT | 权重✓ 微调数据✓ RL环境✗ 配置✓ ckpt✓ | R2 | [论文](https://huggingface.co/spaces/Jiwawa/Jiwawa1.2-Blog) · [权重](https://huggingface.co/Jiwawa/Jiwawa1.2-3B) |
| INTELLECT-4 | Prime Intellect · 2026-12 | deepseek-ai/DeepSeek-V4-Flash-Base → 284B（激活 13B） | SFT → RL → Agentic RL | 权重✓ 微调数据✗ RL环境△ 配置△ ckpt✗ | R2 | [论文](https://arxiv.org/abs/2612.35428) · [代码](https://github.com/PrimeIntellect-ai/prime-rl) · [权重](https://huggingface.co/PrimeIntellect/INTELLECT-4) |
| Hydra 1 Flash | Perplexity · 2026-12 | zai-org/GLM-5.3-Flash → 321B（激活 8/288 experts） | RL → CISPO → Agentic RL | 权重✓ 微调数据✗ RL环境△ 配置✗ ckpt✗ | R2 | [论文](https://arxiv.org/abs/2612.35149) · [代码](https://github.com/perplexityai/hydra) · [权重](https://huggingface.co/perplexity-ai/hydra-1-flash) |
| LLM-jp-4.2-8B Thinking | 日本国立情报学研究所 LLMC · 2026-12 | llm-jp/llm-jp-4-8b-base → 8.59B | SFT → DPO → RLVR → MOPD | 权重✓ 微调数据✓ RL环境△ 配置△ ckpt✗ | R2 | [论文](https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-2-8b/) · [代码](https://github.com/llm-jp/llm-jp-4-cookbook) · [权重](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking) |
| Rufus-Air | Amazon · 2026-09 | GLM-4.5-Air-Base → 106B（激活 12B） | SFT → 推理 RL → 代码 RL → IF RL → 通用 Agent → 代码 Agent → 搜索 Agent → RLHF | 权重? 微调数据△ RL环境△ 配置✓ ckpt✗ | R1 | [论文](https://arxiv.org/abs/2609.29421v1) |

## 组件与工具箱

配方由这些件拼出来，单独收录并标注所属环节。

| 环节 | 项目 | 备注 |
|---|---|---|
| ② 清洗・去重 | dolma / datatrove / NeMo Curator / Data-Juicer / duplodocus / datamap-rs | dolma 与 datatrove 是事实标准 |
| ③ 配比・合成 | Data Designer（NVIDIA）/ Cosmopedia（HF）/ DCLM-Baseline | 配比脚本通常随模型仓一起放 |
| ④ 训练引擎 | Megatron-LM / torchtitan / nanotron / Levanter / GPT-NeoX / open_lm / MaxText / MindSpeed | 选引擎先看卡：NVIDIA / 昇腾 / TPU；torchtitan 新增 816B-A42B MoE recipe |
| ⑤ 中期训练 | 无通用工具，只有配方 | OLMo 的 Dolmino、Nemotron 的两阶段 curriculum |
| ⑥ 后训练 | open-instruct / TRL / verl / OpenRLHF / NeMo-RL / prime-rl + verifiers / slime | Agent RL 还需要沙箱（E2B、Harbor） |
| ⑦ 评测 | lm-evaluation-harness / lighteval / OLMES / OpenCompass | harness 版本必须写进配方 |

## 已知的坑

- **「全部开源」有量级之分。** NVIDIA 给的是主要语料 + 完整 recipe，RL 的 37 个数据集只放约 10–15 个；别按宣传口径估算训练成本。
- **同名不同数。** Nex N3 官方 265.4B/13.8B，媒体写 266B/13B；预训练 token 有 15.4T+0.4T 与 15.8T 两套说法，引用时注明来源。
- **榜单不可横比。** 不同 harness、不同版本、不同 pass@k 拼在一张表里是常态——Rufus-Air 论文自己就声明了这点。
- **许可是分层的。** 权重常是 Apache-2.0 或 OpenMDW，数据常是 ODC-BY／CC BY 4.0／仅研究可用，代码又是另一套，别只标一个。

## 参与贡献

欢迎提交，一个 PR 只加一条，附证据链接。

```bash
pip3 install pyyaml
python3 scripts/render.py --check   # 校验字段
python3 scripts/render.py --write   # 回写中英文两份 README
```

所有条目维护在 [`data/recipes.yaml`](data/recipes.yaml)，两份 README 的表格都由它生成。字段规范与审稿清单见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

代码与数据文件以 [MIT License](LICENSE) 发布，README 内容以 CC0-1.0 发布。

每个条目的权重、语料与代码各自保留原有许可，二次使用前请查看 [`data/recipes.yaml`](data/recipes.yaml) 里的 `license` 字段。
