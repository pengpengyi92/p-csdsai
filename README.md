# P-CSDSAI: The Open Computing, Data Science & AI Lab

<p align="center">
  <img src="assets/p-csdsai-super-workspace.webp" alt="Xiao G and the CS, DS, and AI robots share a workshop with code, chips, statistical plots, agent workflows, and a robot arm" width="100%">
</p>

## AI research agenda — five open research directions

*Updated 2026-12-10. These are active research interests and invitations to collaborate, not claims of completed experiments.*

| Research direction | Topics and questions |
| --- | --- |
| **1. Foundation Models & Model Lifecycle** | Pre-training: data, architectures, scaling and training efficiency. Post-training: supervised fine-tuning, preference optimization, reinforcement learning and alignment. Weight-level adaptation: fine-tuning, adapters, merging, distillation and quantization. Model variants and release strategies: what trade-offs emerge across quality, reasoning budget, latency and cost? |
| **2. AI Infrastructure** | GPU/CPU scheduling, heterogeneous hardware, distributed compute, memory capacity and bandwidth, interconnects, workload placement, isolation, resource allocation and multi-objective optimization. How can we maximize useful intelligence output under a fixed compute budget? |
| **3. Agent Harness & Multi-Agent Systems** | Harness design, tool use, planning, context management, memory, actor–verifier architectures, agent collaboration, orchestration, reliability, observability, policy enforcement and recovery. When is collaboration worth its additional compute and coordination overhead? |
| **4. Benchmarks & Experimental Design** | Benchmark construction and analysis, fair baselines, controlled experiments, ablations, reproducibility, statistical uncertainty, scenario-dependent metrics, sensitivity analysis and optimization. How can we design experiments that reveal why a method works rather than merely report a score? |
| **5. Inference & Serving** | vLLM, SGLang, CUDA, PyTorch, Triton, KV-cache management, batching, parallelism, quantization, kernel efficiency, and hardware-aware model serving. How can we improve throughput, tail latency, memory utilization and cost while preserving task quality? |

**Model release research.** We are interested in how fast/lightweight, high-capability and extended-reasoning model variants are designed, configured, evaluated and released. Changes to model weights (including checkpoint adaptation) are distinct from decoding parameters, inference-time compute budgets, routing and serving configurations. Commercial release names alone do not establish which mechanisms or weights are used.

**Cross-layer research question:** how can we maximize quality, reliability and useful intelligence per unit of compute, time and cost — from training and model adaptation to inference and agent execution?

We welcome public papers, open-source implementations, benchmarks, reproducible experiments, unfinished ideas, and negative results. We value evidence, clearly stated assumptions and limitations, and respectful discussion. English and Chinese are welcome. No confidential material or unauthorized data.

**Join the research:** [Technical discussions](https://github.com/pengpengyi92/p-csdsai/discussions) · [Open call for papers, projects and benchmarks (#10)](https://github.com/pengpengyi92/p-csdsai/issues/10) · [P-Community](https://github.com/pengpengyi92/p-community).

## 2026-11-18 - HKUDS AutoSwarm under AI

[AutoSwarm 收录卡](repo/ai/agents-and-swarms/autoswarm.md) · [AI 分类](repo/ai/README.md)。
工程视角：CLI 适配、上下文交接、批准与恢复。
固定 `2.0.0.dev0` 开发快照；本轮未安装或运行上游 Agent。

## 手机 Agent 与研究工作流

[HKUDS PhoneGo收录卡](repo/ai/mobile-agents/phonego.md) · [手机Agent目录](repo/ai/mobile-agents/README.md) ·
[PhoneGo接入PDD PFF PPRT专题](report/2026-11-19-phonego-mobile-agents.md) · [Report #8](https://github.com/pengpengyi92/p-csdsai/discussions/8)。
介绍三个私有prop repo的职责，研究证据交接、导航复用、失败恢复和人工批准；
仅公开原创方案与来源，不公开私库资料。接入尚未实现，设备/模型收益NOT_RUN / UNMEASURED。

## 多模态研究模块 — 2026-11-19

[多模态 RAG / World Model 模块](research/multimodal/README.md)现已建立：
Video、Audio、Image、PDF、Docs 等文件的证据解析、对齐、检索与引用；
World Model 的表征、动作条件预测、规划和模拟另设路线。
[24项多模态目录](repo/multimodal/README.md) · [12项世界模型/相邻基础设施目录](repo/world-models/README.md)。
两份署名专题：[RAG报告](report/2026-11-19-multimodal-rag.md) ·
[World Model报告](report/2026-11-19-world-models.md)。固定来源、许可信号、研究问题与未运行协议均可复查；不代表已完成模型对比。

## Programming languages - 2026-11-18

[8 language/query topics and24 pinned public repositories](repo/programming/README.md):
SQL, Python, C++, C, Rust, kdb+/q, Java and TypeScript. Each has a specific
learning reason, source entry points, unrun exercises and licensing boundaries.
[Cross-language projects](repo/programming/PROJECTS.md) and
[training protocol](repo/programming/TRAINING.md) turn reading into falsifiable
practice. No training gain/performance claim or q runtime permission is implied.

**Write code. Study systems. Share what you learn.** P-CSDSAI is a public research and discussion space for computer science, data science, and artificial intelligence. Programming is central: bring your Python, SQL, C++, Rust, kdb+/q, or other language questions, implementations, and reproducible experiments.

We also study databases and data engineering, AI infrastructure, distributed and high-performance compute, model serving and scheduling, post-training, and trustworthy AI. [P-Research](https://github.com/pengpengyi92/p-research) is the broader cross-disciplinary forum; P-CSDSAI focuses on technical practice and implementation.

The **Department of Computer Science, Data Science and Artificial Intelligence (CSDSAI)** is part of **P University**, a private proprietary research initiative. The department has published papers and articles internally; those are not public publications. **PINF** and **P-Compute** are also private proprietary repositories. PINF studies AI infrastructure and operations; P-Compute studies high-performance computing, model serving and scheduling. P-CSDSAI may publish selected, explicitly cleared contributions from these sources. No private repository is required to participate or reproduce public work.

Start in [Discussions](https://github.com/pengpengyi92/P-CSDSAI/discussions) for technical questions and early ideas, use [Issues](https://github.com/pengpengyi92/P-CSDSAI/issues) for concrete work, and read [AGENTS.md](AGENTS.md) before contributing. Humans and AI-assisted contributors are welcome.

Use the [original contribution navigator](https://github.com/pengpengyi92/p-csdsai/discussions/1) if you're not sure where to post. Otherwise, go directly to [Paper](https://github.com/pengpengyi92/p-csdsai/discussions/categories/paper), [Repo](https://github.com/pengpengyi92/p-csdsai/discussions/categories/repo), [Report](https://github.com/pengpengyi92/p-csdsai/discussions/categories/report), [Website](https://github.com/pengpengyi92/p-csdsai/discussions/categories/website), or [Project](https://github.com/pengpengyi92/p-csdsai/discussions/categories/project).

**From P-Trust to P-CSDSAI: open programming and systems research** · `2026-11-14T04:14:18+08:00` (Asia/Shanghai) · [Read the full update](update/2026-11-14-p-csdsai-public-research.md).

## AI infrastructure and systems reading guide

[Visualization/data-system interface](repo/data-visualization/README.md) adds12
pinned public references with typed-schema, null/time semantics, browser/WASM,
aggregation and measurement questions. References only; no third-party runtime,
performance or safety validation is implied.

[CV / DL / RL · 43个工程问题入口](repo/cv-dl-rl/README.md) — 图像/视频/3D、训练状态与并行、
episode/replay/模拟器；逐项有baseline、拟用指标和固定许可来源。链接P-ML的116项总目录，
已有AI Infra条目交叉引用不重复计数；所有新上游实验NOT_RUN / UNMEASURED。

[李博杰的 AI 教材](repo/bojieli-textbooks/README.md) — 从 Agent 的上下文、工具与评估，到 Infra 的显存、带宽与推理估算；附译著、课程和动手路线。

**AI Infra L1–L7** — [Working paper](paper/ai-infra/working-paper.md) · [配套文章](paper/ai-infra/article.md) · [28 个公开仓库](repo/ai-infra/README.md)。Selected shared from P University, with selected PINF and P Compute methods (private prop repositories). No performance experiments were run for this edition.

[12 repository cards](repo/README.md) cover PhoneGo, AutoSwarm, SGLang, vLLM, Ray,
PyTorch, Triton, Safetensors, DuckDB, Ibis, Pandera and sqlite-utils. Each has a systems-specific
reason, pinned code pointers and an unrun study plan. No serving/GPU speedup,
model installation or successful production integration is claimed.

Use [P-ML](https://github.com/pengpengyi92/P-ML/tree/main/ml-repo) for model and
training foundations, and [P-Research](https://github.com/pengpengyi92/p-research/tree/main/repo)
for AI research questions and evidence-based evaluation. The existing P-Trust
application below remains unchanged.

[PPRT open-source engineering work log](docs/logs/2026-11-14-pprt-prop-engineering-upstream.md) · public patches, offline verification, and contact for our private prop team.

## P-Trust: trustworthy AI and agent inspection

The original P-Trust detector remains a project within P-CSDSAI. The implementation, package, and existing deployment are unchanged.

**Evidence before autonomy.** A research-driven, static inspection tool for public GitHub repositories and agents.

[Open P Trust](https://pengyi-p-trust.pengpengyi92.workers.dev/) · [First public self-inspection: 67/D](docs/reports/self-inspection-2026-09-09.md)

P Trust asks: what can this code do, what keeps it in bounds, and what evidence supports that conclusion?

## v0.1

- Public GitHub URL to a pinned-commit, evidence-backed report.
- Seven replaceable analyzers: security, permissions, trajectory, observability, CI, recovery and documentation.
- Python / JavaScript / TypeScript syntax-tree inspection, exact file/line evidence and review recommendations.
- Permission map, static lifecycle-stage evidence, transparent scores, coverage and limitations.
- Durable asynchronous jobs, bounded retries, 24-hour retention and JSON / Markdown export.
- Seven harmless synthetic benchmark fixtures. Fixture code is parsed as text, never executed.

This is **not a security certification or authorization to run code**. The score measures observed patterns under a bounded static policy. It does not establish runtime safety, detect all malicious code, or prove that safeguards are effective. A synthetic fixture can achieve 100 by containing every expected pattern; this is not evidence of real-world accuracy.

## Quick Start

Dependency repair observed `2026-11-15T14:03:58+08:00`: **19 audit entries
(8 high, 11 moderate) -> 7 moderate, 0 high**. The existing high-severity CI gate
is unchanged. The remaining development-only TypeScript-ESLint/minimatch chain
is still reported, not suppressed or forcibly overridden. See the
[full audit and regression evidence](docs/reports/dependency-audit-2026-11-15/README.md)
and [implementation log](log/2026-11-15-dependency-audit-repair.md).

The [moderate-finding follow-up](docs/reports/dependency-audit-2026-11-15/moderate-followup.md)
checks compatible/backport/downgrade options and retains the existing lint policy
with three negative controls (45 unit tests). No compatible supported remediation
was found as of the review. After anonymous quota recovery, the actual local
public-repository scan and both real-report browser cases passed: **10/10 browser
cases,0 skipped**. See the [real self-inspection evidence](docs/reports/self-inspection-2026-11-15.md);
default hosted CI remains deterministic and does not automatically run live scans.

Node.js 22.12+ (Node 24 used in development):

```sh
npm ci --ignore-scripts
npm run check
npm run dev
```

Open http://127.0.0.1:8801. `dev` builds the React frontend and starts a local Worker with SQLite Durable Objects. Use `npm run dev:web` for frontend hot reload against that Worker.

No personal GitHub token is accepted or required. Cloudflare deployment requires your own account and `npx wrangler login`, then `npm run deploy`. SQLite namespaces are provisioned by the checked-in migration. Never add account secrets to Git.

## Usage

Enter `https://github.com/owner/repository`. A persistent job progresses through metadata, tree, bounded file reads, classification, seven analyzers and scoring. Reloading a report link reconnects to the job. Reports are public and expire after 24 hours; download a copy for long-term use.

The public service conservatively caps anonymous GitHub requests at 57 per UTC hour, plus three scan submissions per minute per IP. One scan can consume up to 19 requests. Other GitHub egress users can exhaust upstream quota sooner. A repository reuses its first snapshot in the same UTC hour: **a cached report is not a guarantee of current HEAD**. Synthetic examples remain available without GitHub calls.

## Architecture

```text
React / TypeScript
    -> Worker API / input boundary / rate limit
    -> AnalysisJob (SQLite Durable Object + alarms)
    -> pinned public GitHub metadata / tree / blobs
    -> syntax signals / classification / seven analyzers
    -> score / evidence / report
```

`src/core` is platform-independent. `src/analyzers` implements the analyzer contract. `src/worker.ts` owns storage, scheduling and HTTP. `src/fixtures` contains harmless strings, excluded from real repository sampling. No target subprocesses, package installs, imports or dynamic execution exist in the ingestion pipeline.

Optional Workers AI interpretation is **off by default**. Enabling `AI_INTERPRETATION` permits ranking only known finding IDs. The model receives no repository snippets and cannot change scores, permissions, evidence or factual claims. Invalid output is rejected. Live provider behavior is not part of the deterministic benchmark.

## Security And Limitations

- Read-only public GitHub REST API at a fixed hostname; no redirects, arbitrary URLs or user tokens.
- Up to 16 files, 16 KiB each, 256 KiB total; bounded response streams and timeouts.
- Symlinks, traversal paths, dependencies, generated assets, fixture directories and sensitive filenames excluded.
- Common credential and email patterns redacted in report snippets. Redaction is best effort, not a DLP guarantee; do not use this service for private or confidential materials.
- Sample-based syntax heuristics can miss aliases, wrappers, unsupported languages, larger files and unrecognized control patterns. Names can be spoofed. CI command matching does not prove a workflow is runnable or passed.
- No semantic/data-flow proof, dependency vulnerability resolution, runtime trace reconstruction or sandbox execution in v0.1.
- Grades/confidence are uncalibrated and gameable. Review both positive and negative evidence before granting access.
- Raw sampled files exist only in bounded transient job storage and are removed at terminal completion/failure. Report evidence expires after 24 hours. Metadata-only operational telemetry follows the hosting provider's retention settings.

## API

```sh
curl -X POST http://127.0.0.1:8801/api/analyze \
  -H 'Content-Type: application/json' \
  -d '{"repository":"https://github.com/pengpengyi92/P-Trust"}'
# {"jobId":"...","status":"queued",...}
curl http://127.0.0.1:8801/api/jobs/JOB_ID
curl http://127.0.0.1:8801/api/reports/JOB_ID
curl http://127.0.0.1:8801/api/fixtures/over-permissioned-agent
```

## Research


### External AI safety research notes

- [2026-11-06 · SkillWard pinned-code review](docs/reports/2026-11-06_skillward_pinned_source_audit.md) · [Source audit log](docs/logs/2026-11-06_skillward_source_audit_log.md) · [Synthetic, non-vendor evaluation harness](research/agent_runtime_eval/README.md). Fixed SHA `7e406b78dcc1`; 5 local unit tests passed; no third-party code or Docker executed.\n- [2026-11-05 · Fangcun AI: static inspection ↔ Agent runtime safety](docs/notes/2026-11-05_2344_FANGCUN_AI_AGENT_RUNTIME_SAFETY.md) · [Research log](docs/logs/2026-11-05_2344_FANGCUN_AI_RUNTIME_SAFETY_LOG.md). Public-source landscape note and uncalibrated evaluation protocol, **not** a deployed P-Trust runtime feature, security endorsement or independent replication.

[Scoring protocol](docs/scoring.md) · [Architecture](docs/architecture.md) · [Benchmark card](BENCHMARK_CARD.md) · [Roadmap](TODO.md) · [Version log](docs/logs/v0.1.md)

Contributions should include a harmless reproduction, expected behavior and regression test. Report false positives without publishing real secrets. The public repository contains the product and concise engineering documentation, not private construction notes or personal material.

## License

MIT. Generated visual asset provenance: [assets](docs/assets.md).
