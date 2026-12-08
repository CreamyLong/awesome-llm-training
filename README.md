# Awesome LLM Training Recipes



![Awesome](https://awesome.re/badge.svg)



![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)



![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)



![Recipes](https://img.shields.io/badge/recipes-17-informational)

> **Open and reproducible**
>
>  training recipes for large language models — the data mix, configs, code and compute budget behind the numbers, not the leaderboard ranks.
> 只收「开放且可复现」的训练配方：数据配比、配置、代码与算力预算，而不是榜单名次。

**English** · [简体中文](README.zh-CN.md)

## Contents



* [What Counts as a Recipe](#what-counts-as-a-recipe)

* [Grading: R0–R4](#grading-r0r4)

* [Pretraining, End-to-End](#pretraining-end-to-end)

* [Post-Training & RL](#post-training--rl)

* [Toolbox](#toolbox)

* [Pitfalls](#pitfalls)

* [Contributing](#contributing)

* [License](#license)

## What Counts as a Recipe

A recipe is made of six deliverables. Miss one and the entry gets downgraded.



| # | Deliverable                                                                          | What breaks without it                                          |
| - | ------------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| 1 | Starting checkpoint, or a `from scratch` claim plus architecture                     | You cannot tell where the experiment begins                     |
| 2 | Data: sources, mixture, token count, license                                         | The distribution cannot be rebuilt, so the metrics mean nothing |
| 3 | Training config: hyperparameters, parallelism, precision (BF16/FP8/FP4), stage split | You are guessing                                                |
| 4 | Code: training entry point, data pipeline, post-training scripts                     | Nothing runs                                                    |
| 5 | Evaluation: harness, version, decontamination method                                 | Numbers cannot be aligned                                       |
| 6 | Engineering constraints: accelerator type, count, wall-clock, cost                   | You cannot judge whether you can afford it                      |

**Item 6 is the one most often skipped, and it decides everything.** A report that says "we trained on 25T tokens" without GPUs and wall-clock is marketing, not a recipe.

## Grading: R0–R4



| Grade  | Meaning                                                                                         | Typical examples                                        |
| ------ | ----------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| **R0** | Weights only, or weights plus inference notes                                                   | Llama, Qwen, DeepSeek, Kimi, GLM, gpt-oss               |
| **R1** | Recipe text only: no code, no data, weights unclear                                             | Rufus-Air, Maco-RL                                      |
| **R2** | Weights + recipe + data *or* code                                                               | DCLM-7B                                                 |
| **R3** | Weights + data + code + configs; main stages can be re-run                                      | Pythia, SmolLM3, INTELLECT-3, MiniMind, Tülu 3          |
| **R4** | R3 + intermediate checkpoints/logs + post-training and RL environments; end-to-end reproducible | OLMo 3, Apertus, Marin, K2-Horizon, Nemotron 3, MAP-Neo |

This list only includes **R2 and above**. R0/R1 material is attached as a note under a related entry when the method itself is irreplaceable, never as a standalone row.

## Pretraining, End-to-End

Covers corpus → cleaning & dedup → mixture → training engine → midtraining & long context.



| Name                            | Org / Date                                    | Scale                                              | Data                            | Openness                              | Grade | Paper / Code                                                                                                                                                                                       |
| ------------------------------- | --------------------------------------------- | -------------------------------------------------- | ------------------------------- | ------------------------------------- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| K2-Horizon                      | LLM360 · 2026-11                              | 0.9B,3.7B,7B,32B,36B-A4B,375B-A23B (4B,23B active) | 22T                             | weights✓ corpus✓ code✓ configs✓ ckpt✓ | R4    | [paper](https://arxiv.org/pdf/2611.21003) · [code](https://github.com/LLM360) · [weights](https://huggingface.co/LLM360)                                                                           |
| Nemotron 3 Nano / Super / Ultra | NVIDIA · 2025-12                              | 30B,120B,550B (3B,12B,55B active)                  | 20T,25T                         | weights✓ corpus△ code✓ configs✓ ckpt△ | R4    | [paper](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Super-Technical-Report.pdf) · [code](https://github.com/NVIDIA-NeMo/Nemotron) · [weights](https://huggingface.co/nvidia) |
| OLMo 3 / 3.1                    | Ai2 · 2025-11                                 | 7B,32B                                             | 5.93T,5.50T                     | weights✓ corpus✓ code✓ configs✓ ckpt✓ | R4    | [paper](https://arxiv.org/pdf/2512.13961v1.pdf) · [code](https://github.com/allenai/OLMo-core) · [weights](https://huggingface.co/allenai)                                                         |
| Apertus 1.0 / 1.5               | Swiss AI（ETH Zurich + EPFL） · 2025-09         | 8B,70B                                             | 15T,19T,17T                     | weights✓ corpus✓ code✓ configs✓ ckpt✓ | R4    | [paper](https://arxiv.org/pdf/2509.14233) · [code](https://github.com/swiss-ai) · [weights](https://huggingface.co/swiss-ai)                                                                       |
| Marin 8B / 32B / 535B-A23B      | Stanford CRFM · 2025-07                       | 8B,32B,535B (23B active)                           | 18.75T                          | weights✓ corpus△ code✓ configs✓ ckpt✓ | R4    | [paper](https://marin.readthedocs.io/en/latest/reports/marin-8b-retro/) · [code](https://github.com/marin-community/marin) · [weights](https://huggingface.co/marin-community)                     |
| MAP-Neo                         | M-A-P · 2024-05                               | 7B                                                 | 4.5T                            | weights✓ corpus✓ code✓ configs✓ ckpt✓ | R4    | [paper](https://arxiv.org/abs/2405.19327) · [code](https://github.com/multimodal-art-projection/MAP-NEO) · [weights](https://huggingface.co/m-a-p)                                                 |
| Prelude 9B                      | OpenEuroLLM consortium · 2026-12              | 9B                                                 | 9.79T                           | weights✓ corpus△ code✓ configs✓ ckpt✓ | R3    | [paper](https://openeurollm.eu/blog/prelude-announcement) · [code](https://github.com/OpenEuroLLM/oellm-autoexp) · [weights](https://huggingface.co/openeurollm/prelude-base)                      |
| Olmicro 275M–2.7B               | Ai2 · 2026-11                                 | 275M,450M,810M,1.4B,2.7B                           | 423B–5.07T (+200B mid/long-ctx) | weights✓ corpus△ code✓ configs✓ ckpt✓ | R3    | [paper](https://allenai.org/papers/olmicro) · [code](https://github.com/allenai/olmicro) · [weights](https://huggingface.co/allenai/olmicro-2.7b-base)                                             |
| SmolLM3                         | Hugging Face · 2025-07                        | 3B                                                 | 11.2T                           | weights✓ corpus✓ code✓ configs✓ ckpt✓ | R3    | [paper](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) · [code](https://github.com/huggingface/smollm) · [weights](https://huggingface.co/HuggingFaceTB)                                         |
| MiniMind                        | Independent (jingyaogong) · 2024-07           | 64M,198M (64M active)                              | undisclosed                     | weights△ corpus△ code✓ configs✓ ckpt△ | R3    | [code](https://github.com/jingyaogong/minimind)                                                                                                                                                    |
| Pythia                          | EleutherAI · 2023-04                          | 70M,160M,410M,1B,1.4B,2.8B,6.9B,12B                | 300B                            | weights✓ corpus✓ code✓ configs✓ ckpt✓ | R3    | [paper](https://arxiv.org/abs/2304.01373) · [code](https://github.com/EleutherAI/pythia) · [weights](https://huggingface.co/EleutherAI)                                                            |
| Nex N3-266B-Base                | Shanghai Innovation Institute (SII) · 2026-12 | 265.4B (13.8B active)                              | 15.4T,15.8T                     | weights? corpus? code? configs△ ckpt✗ | R2    | [code](https://github.com/sii-nex/Nex-N3-266B-Base)                                                                                                                                                |
| DCLM-7B                         | DataComp-LM · 2024-06                         | 7B                                                 | 2.6T                            | weights✓ corpus✓ code✓ configs✓ ckpt✗ | R2    | [paper](https://arxiv.org/abs/2406.11794) · [code](https://github.com/mlfoundations/dclm) · [weights](https://huggingface.co/mlfoundations)                                                        |


## Post-Training & RL

Covers SFT → preference optimization → RLVR → agentic RL. The base model may be someone else's (GLM-4.5-Air, Qwen3.5), but the **stage design, data, rewards and environments** must be public.



| Name        | Org / Date                | Scale                                | Stages                                                                                      | Openness                                          | Grade | Paper / Code                                                                                                                                          |
| ----------- | ------------------------- | ------------------------------------ | ------------------------------------------------------------------------------------------- | ------------------------------------------------- | ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| INTELLECT-3 | Prime Intellect · 2025-11 | GLM-4.5-Air-Base → 106B (12B active) | SFT → RL                                                                                    | weights✓ post-train data✓ RL envs✓ configs✓ ckpt△ | R3    | [paper](https://arxiv.org/pdf/2512.16144) · [code](https://github.com/PrimeIntellect-ai/prime-rl) · [weights](https://huggingface.co/PrimeIntellect)  |
| Tülu 3      | Ai2 · 2024-11             | Llama 3.1 Base → 8B,70B,405B         | SFT → DPO → RLVR                                                                            | weights✓ post-train data✓ RL envs△ configs✓ ckpt△ | R3    | [paper](https://arxiv.org/abs/2411.15124) · [code](https://github.com/allenai/open-instruct) · [weights](https://huggingface.co/allenai)              |
| MolmoWeb 2  | Ai2 · 2026-12             | Qwen3.5 → 4B,9B,27B                  | SFT → GRPO                                                                                  | weights✓ post-train data✓ RL envs△ configs? ckpt△ | R2    | [paper](https://allenai.org/papers/molmoweb2) · [code](https://github.com/allenai/molmoweb) · [weights](https://huggingface.co/allenai/molmoweb2_27B) |
| Rufus-Air   | Amazon · 2026-09          | GLM-4.5-Air-Base → 106B (12B active) | SFT → Reasoning RL → Coding RL → IF RL → General Agent → Coding Agent → Search Agent → RLHF | weights? post-train data△ RL envs△ configs✓ ckpt✗ | R1    | [paper](https://arxiv.org/abs/2609.29421v1)                                                                                                           |


## Toolbox

A recipe is assembled from these parts; they are listed separately, tagged with the stage they belong to.



| Stage                 | Projects                                                                                   | Note                                               |
| --------------------- | ------------------------------------------------------------------------------------------ | -------------------------------------------------- |
| ② Cleaning & dedup    | dolma / datatrove / NeMo Curator / Data-Juicer / duplodocus / datamap-rs                   | dolma and datatrove are the de-facto standard      |
| ③ Mixture & synthesis | Data Designer (NVIDIA) / Cosmopedia (HF) / DCLM-Baseline                                   | Mixture scripts usually ship inside the model repo |
| ④ Training engine     | Megatron-LM / torchtitan / nanotron / Levanter / GPT-NeoX / open\_lm / MaxText / MindSpeed | Pick by hardware: NVIDIA / Ascend / TPU            |
| ⑤ Midtraining         | No general tool, only recipes                                                              | OLMo's Dolmino, Nemotron's two-stage curriculum    |
| ⑥ Post-training       | open-instruct / TRL / verl / OpenRLHF / NeMo-RL / prime-rl + verifiers / slime             | Agent RL also needs sandboxes (E2B, Harbor)        |
| ⑦ Evaluation          | lm-evaluation-harness / lighteval / OLMES / OpenCompass                                    | Harness versions must be pinned in the recipe      |

## Pitfalls



* **"Fully open" has a range.** NVIDIA releases major portions of the corpus plus the full recipe, but only \~10–15 of 37 RL datasets. Do not estimate training cost from the press release.

* **Same work, different numbers.** Nex N3 is 265.4B/13.8B officially but 266B/13B in the press; pretraining tokens appear as both 15.4T+0.4T and 15.8T. Cite the source.

* **Leaderboards are not comparable.** Different harnesses, versions and pass@k get stitched into one table all the time — the Rufus-Air paper says so about its own results.

* **Licenses come in layers.** Weights are often Apache-2.0 or OpenMDW, data is ODC-BY / CC BY 4.0 / research-only, and code is separate again. Never label them with one tag.

## Contributing

Contributions are welcome — one entry per PR, with evidence links.



```
pip3 install pyyaml
python3 scripts/render.py --check   # validate fields
python3 scripts/render.py --write   # rewrite both READMEs
```

All entries live in [data/recipes.yaml](data/recipes.yaml); both READMEs are generated from it. See [CONTRIBUTING.md](CONTRIBUTING.md) for the field spec and the review checklist.

## License

Code and data files are released under the [MIT License](LICENSE). The README content is released under CC0-1.0.

Each listed recipe keeps its own license — check the `license` fields in `data/recipes.yaml` before reusing weights, corpora or code.