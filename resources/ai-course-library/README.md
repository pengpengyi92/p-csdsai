# AI Learning Library · External textbooks and courses

**Curated:** 2026-12-18 (Asia/Shanghai) · P-CSDSAI

[Course directory](../../courses/README.md) · [Reading library](../README.md) · [Curriculum](../../curriculum/README.md) · [Bojie Li textbook and course index](../../repo/bojieli-textbooks/README.md)

A curated route through mathematics, machine learning, foundation models, inference systems, agent systems and an applied quantitative-finance research track. These are **external learning references**, not P-CSDSAI courses, endorsements, partnerships or completed training. We link to the original providers; no third-party courseware or book is mirrored. A public course page does not imply unrestricted access to lectures, assignments, enrollment or certificates.

## Textbooks: AI Agent and AI Infrastructure

| Resource | Author | Topics | Access / scope | P-CSDSAI route |
| --- | --- | --- | --- | --- |
| [深入理解 AI Agent：设计原理与工程实践](https://github.com/bojieli/ai-agent-book) | Bojie Li (李博杰) | Context, tools, memory, evaluation, multi-agent engineering | Open book; upstream Apache-2.0 for original material; check individual assets and experiments | [AI401](../../courses/AI401-agent-systems/README.md) |
| [深入理解 AI Infra：量化分析与系统设计](https://github.com/bojieli/ai-infra-book) | Bojie Li (李博杰) | Model workload, accelerators, memory, serving, distributed inference and scheduling | Open book; upstream Apache-2.0 for original material; third-party terms differ | [AI302](../../courses/AI302-ai-infrastructure/README.md) |

Use the [existing detailed book index](../../repo/bojieli-textbooks/README.md) for pinned editions, author/translator credits, chapter routes and companion courses. This table cross-lists the two original books rather than adding duplicate source records.

## Stanford University

| Course | Learning focus | Original source / observed access | P-CSDSAI route |
| --- | --- | --- | --- |
| CS229 · Machine Learning | Regression, classification, unsupervised learning, generalization | [Course site](https://cs229.stanford.edu/) (public course page, materials vary) | [AI101](../../courses/AI101-machine-learning/README.md) |
| CS224N · Natural Language Processing with Deep Learning | Neural NLP, representations, language understanding | [Course site](https://web.stanford.edu/class/cs224n/) (public syllabus; some materials require login) | [AI301](../../courses/AI301-large-language-models/README.md) |
| CS234 · Reinforcement Learning | MDPs, policy evaluation, exploration and offline RL | [Winter 2026 course](https://web.stanford.edu/class/cs234/) · [Lecture materials](https://web.stanford.edu/class/archive/cs/cs234/cs234.1264/modules.html) (public reading/slides; video access may vary) | [AI202](../../courses/AI202-reinforcement-learning/README.md) |
| CS336 · Language Modeling from Scratch | Data, tokenization, Transformer implementation, model training and evaluation | [Course site](https://cs336.stanford.edu/) · [2025 course archive](https://web.stanford.edu/class/cs336/) | [AI301](../../courses/AI301-large-language-models/README.md), [AI302](../../courses/AI302-ai-infrastructure/README.md) |
| CS25 · Transformers United | Research seminar on Transformer architectures and applications | [Seminar site](https://web.stanford.edu/class/cs25/) (public information; not a complete implementation curriculum) | [AI301](../../courses/AI301-large-language-models/README.md) |
| CS329Z · Engineering AI Agents | RAG, tools, agent loops, evaluation, DSPy and system design | [Fall 2026 course site](https://cs329z.stanford.edu/) (public syllabus; enrollment/assignment access not assumed) | [AI401](../../courses/AI401-agent-systems/README.md) |

## UCLA · Mathematical and statistical finance

### MATH 285J · Agentic AI for Autonomous Research in Quantitative Finance

**Instructor:** Mihai Cucuringu · Spring 2026 · [Official syllabus (PDF)](https://www.math.ucla.edu/~mihai/MATH_285J__Agentic_AI_Quant_Finance.pdf) · [Faculty teaching page](https://www.math.ucla.edu/~mihai/index.html).

This project-based course connects multi-agent software with empirical financial research: literature synthesis, hypothesis formation, data and code, experiments, and research communication. It covers low-frequency investment problems and high-frequency market microstructure while emphasizing independent validation, realistic costs, leakage and robustness. The public syllabus is verified; public access to all lectures, datasets or assignments is **not established**.

**P-CSDSAI study question:** Can an agent-assisted workflow produce more correctly evidenced research outputs than a fixed-script or single-agent baseline under equal resource limits? Keep separate software reliability and economic performance metrics. Use a rights-cleared fixture, timestamped inputs, a frozen evaluation split, a recorded budget, explicit human approvals, and no live execution. This is a proposed educational exercise, not a claim from UCLA or a completed result.

| Related UCLA course | Learning focus | Original source / observed access |
| --- | --- | --- |
| MATH 279 · Data Science and Machine Learning for Finance — Mihai Cucuringu, Winter 2026 | Financial time series, clustering, statistical learning, portfolios, volatility, microstructure | [Official syllabus (PDF)](https://www.math.ucla.edu/~mihai/Math_279_Syllabus_Winter_2026.pdf); syllabus only verified |
| ECON 457 · Agentic Finance | Forecasting, sentiment, portfolio analysis and agents | [UCLA MQE course catalog](https://master.econ.ucla.edu/about-us/courses/); example offering, not a verified open lecture course |

The finance branch builds on [DS201](../../courses/DS201-data-science/README.md), [AI101](../../courses/AI101-machine-learning/README.md), [AI202](../../courses/AI202-reinforcement-learning/README.md) and [AI401](../../courses/AI401-agent-systems/README.md). It is an application route, not a new required course.

## Additional open-learning routes

| Resource | Instructor / institution | Learning focus | Original source / observed access |
| --- | --- | --- | --- |
| 6.S191 · Introduction to Deep Learning | MIT; Alexander Amini and Ava Amini | Deep learning foundations, neural networks and applied practice | [2025 course site](https://introtodeeplearning.com/2025/); public materials |
| Large Language Model Agents | UC Berkeley MOOC; Dawn Song and Xinyun Chen, Fall 2024 | Agent reasoning, tooling, memory and applications | [MOOC archive and video syllabus](https://llmagents-learning.org/f24); completed iteration, recorded lectures linked |
| AI Agentic Design Patterns with AutoGen | DeepLearning.AI; Chi Wang and Qingyun Wu (吴青云) | Reflection, tool use, planning, multi-agent collaboration and financial-analysis exercises | [Course page](https://www.deeplearning.ai/courses/ai-agentic-design-patterns-with-autogen) · [Official introductory lesson](https://www.youtube.com/watch?v=6gnvm-8NEmA); account, graded materials or certificate may require access |

## Suggested learning paths (original P-CSDSAI guidance)

| Path | External resources | Evidence to aim for |
| --- | --- | --- |
| Foundations → Models | CS229 → 6.S191 → CS224N → CS336 | Implement a small model, document a gradient check and a fixed evaluation split. |
| Models → Infrastructure | CS336 → Bojie Li's Infra book | Estimate weight/KV memory, then measure one controlled CPU or permitted GPU workload; report estimates and observations separately. |
| Agents → Multi-Agent Systems | Bojie Li's Agent book → Berkeley MOOC → CS329Z → AutoGen course | Compare one agent with a bounded multi-agent workflow using the same tasks and tool budget, including failures. |
| AI × Quantitative Research | CS234 → UCLA MATH 279 → UCLA MATH 285J; ECON 457 for additional syllabus reading | A reproducible, point-in-time research report and an independently checked evaluation trace. No live orders or guaranteed returns. |

## Evidence and maintenance

- 2 cross-listed original textbooks, 6 Stanford courses/seminars, 3 UCLA course references, and 3 additional learning routes (14 references in this curated index).
- Verify original source, course edition, access and rights before adding material; public availability is not permission to redistribute.
- External lessons and exercises have not been independently executed or completed for this catalog. Proposed projects remain **NOT_RUN / UNMEASURED**.
- The existing 14 P-CSDSAI outlines and one DS101 pilot are unchanged; this index is an external resource layer, not a certification or course-count expansion.
