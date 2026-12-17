<h1 align="center">🎓 P-CSDSAI</h1>
<p align="center"><strong>Open Computer Science, Data Science &amp; AI Education</strong><br>
Learn, teach, understand, and build intelligent systems.</p>

<p align="center">
  <img src="assets/p-csdsai-super-workspace.webp" alt="Xiao G and the CS, DS, and AI robots share a workshop with code, chips, statistical plots, agent workflows, and a robot arm" width="100%">
</p>

<p align="center">
  <a href="https://github.com/pengpengyi92/p-csdsai"><img src="https://img.shields.io/github/stars/pengpengyi92/p-csdsai" alt="GitHub stars"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/forks"><img src="https://img.shields.io/github/forks/pengpengyi92/p-csdsai" alt="GitHub forks"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/issues"><img src="https://img.shields.io/github/issues/pengpengyi92/p-csdsai" alt="Open issues"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/actions/workflows/ci.yml"><img src="https://github.com/pengpengyi92/p-csdsai/actions/workflows/ci.yml/badge.svg" alt="CI: P-Trust quality and regression"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/actions/workflows/repo-catalog.yml"><img src="https://github.com/pengpengyi92/p-csdsai/actions/workflows/repo-catalog.yml/badge.svg" alt="Catalog checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/pengpengyi92/p-csdsai" alt="MIT License"></a>
  <a href="curriculum/README.md"><img src="https://img.shields.io/badge/curriculum-14%20outlines%20%7C%201%20pilot-146756" alt="Curriculum: 14 outlines and one pilot lesson"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/commits/main/"><img src="https://img.shields.io/github/last-commit/pengpengyi92/p-csdsai" alt="Last commit"></a>
</p>

<p align="center">
  <a href="#courses">📚 Courses</a> ·
  <a href="#learning-paths">🛤️ Learning paths</a> ·
  <a href="labs/README.md">🧪 First lab</a> ·
  <a href="resources/README.md">🗂️ Library</a> ·
  <a href="P-TRUST.md">🛡️ P-Trust</a> ·
  <a href="#education-community">💬 Community</a> ·
  <a href="#contributing">🤝 Contribute</a>
</p>

P-CSDSAI is an open educational initiative for students, educators, researchers, engineers and AI agents. Each course starts with a question. Work through the mathematics, implement an idea and explain what the evidence supports.

**Can a service get faster by failing more often?** In the [15-minute DS101 pilot](labs/README.md), compare two synthetic request traces. Predict which service meets more deadlines before you run the code. The plain Python route needs no GPU, account or extra packages.

## 📢 News

- **2026-12-18** · [AI Learning Library](resources/ai-course-library/README.md): external textbooks, Stanford, UCLA, Berkeley, MIT and AutoGen learning routes, with a distinct agentic quantitative research branch. The 14 internal outlines and DS101 pilot remain unchanged.
- **2026-12-15** · The [course directory](courses/README.md) opens with **14 outlines and one runnable pilot lesson**. Follow one of [five learning paths](#learning-paths) or [propose a lesson](https://github.com/pengpengyi92/p-csdsai/issues).
- **2026-12-10** · [Five open AI research directions](RESEARCH_ARCHIVE.md#ai-research-agenda--five-open-research-directions) remain available as project questions.

[Earlier announcements](RESEARCH_ARCHIVE.md) · [Original transition from P-Trust](update/2026-11-14-p-csdsai-public-research.md)

## 🧭 Educational Mission

**Theory → Mathematical understanding → Implementation → Experiment → Evaluation → Reflection**

Start with a prediction that a test could overturn. In DS101, the median measures completed requests. The deadline success rate counts **all attempts**. Changing the denominator changes the question.

The [course template](curriculum/COURSE_TEMPLATE.md) asks authors to define objectives and prerequisites, explain concepts and mathematical assumptions in lecture notes, and connect notebooks and coding exercises to assignments, applied projects, references and reproducible evaluation.

## 🗺️ Curriculum Overview

The three disciplines share a question: what happens to a result when the system, the data or the decision rule changes? **Planned** means there is no dedicated teaching module yet, even when the library contains related reading.

| Discipline | Where to start | Planned |
| --- | --- | --- |
| 💻 Computer Science | Foundations, programming, data structures and algorithms, databases, operating systems and computer networks (CS101–CS302). | Software engineering, computer architecture, distributed systems, high-performance computing, GPU and CUDA programming. |
| 📊 Data Science | Statistics and data analysis (DS101, DS201), with Python in the pilot and database joins in CS202. | Mathematics for data science, linear algebra, probability, statistical inference, visualization, Python and SQL as a sequence, data engineering, time series, numerical optimization and experimental design. |
| 🤖 Artificial Intelligence | Machine learning and model evaluation, deep learning, reinforcement learning, large language models, AI infrastructure and intelligent agents (AI101–AI401). | Computer vision, natural language processing, foundation models, efficient inference, broader AI evaluation and trustworthy AI courses. |

## 📚 Courses

Each [outline](courses/README.md) includes preparation, a mathematical objective, a proposed practical and evidence to submit. **DS101 is one of the 14 outlines** and also has a pilot. No course is complete.

| Course ID | Course Title | Discipline | Status | Materials |
| --- | --- | --- | --- | --- |
| CS101 | Computer Science | Computer Science | Outline Available | [Encoding and state](courses/CS101-computer-science/README.md) |
| CS102 | Programming | Computer Science | Outline Available | [Input contracts](courses/CS102-programming/README.md) |
| CS201 | Data Structures & Algorithms | Computer Science | Outline Available | [Lookup costs](courses/CS201-data-structures-algorithms/README.md) |
| CS202 | Databases | Computer Science | Outline Available | [Join multiplicity](courses/CS202-databases/README.md) |
| CS301 | Operating Systems | Computer Science | Outline Available | [Scheduling](courses/CS301-operating-systems/README.md) |
| CS302 | Computer Networks | Computer Science | Outline Available | [Request timelines](courses/CS302-computer-networks/README.md) |
| DS101 | Statistics | Data Science | **Pilot Available** | [Median and p95](courses/DS101-statistics/README.md) · [Run the lab](labs/README.md) |
| DS201 | Data Science | Data Science | Outline Available | [Point-in-time joins](courses/DS201-data-science/README.md) |
| AI101 | Machine Learning | AI | Outline Available | [Classifier baselines](courses/AI101-machine-learning/README.md) |
| AI201 | Deep Learning | AI | Outline Available | [Gradient checks](courses/AI201-deep-learning/README.md) |
| AI202 | Reinforcement Learning | AI | Outline Available | [Policy evaluation](courses/AI202-reinforcement-learning/README.md) |
| AI301 | Large Language Models | AI | Outline Available | [KV cache size](courses/AI301-large-language-models/README.md) |
| AI302 | AI Infrastructure | AI | Outline Available | [Batching](courses/AI302-ai-infrastructure/README.md) |
| AI401 | Agent Systems | AI | Outline Available | [Retry limits](courses/AI401-agent-systems/README.md) |

## 🛤 Learning Paths

Choose a goal below. Linked codes lead to outlines. Prerequisites are recommendations, so equivalent experience counts. The [curriculum guide](curriculum/README.md) also keeps the four original project routes.

| Goal | Route | Evidence to aim for |
| --- | --- | --- |
| 🖥️ Computing Systems | [CS101](courses/CS101-computer-science/README.md) → [CS102](courses/CS102-programming/README.md) → [CS201](courses/CS201-data-structures-algorithms/README.md) → Architecture *(Planned)* → [CS301](courses/CS301-operating-systems/README.md) → [CS302](courses/CS302-computer-networks/README.md) → Distributed systems *(Planned)* | A request timeline separating wait, compute and transfer. |
| 📈 Data Science | Math and probability *(Planned)* → [CS102](courses/CS102-programming/README.md) → [DS101](courses/DS101-statistics/README.md) + [CS202](courses/CS202-databases/README.md) → [DS201](courses/DS201-data-science/README.md) → Inference *(Planned)* | A timestamped dataset and a test that catches future information. |
| 🧠 Machine Learning | Linear algebra *(Planned)* + [DS201](courses/DS201-data-science/README.md) → [AI101](courses/AI101-machine-learning/README.md) → [AI201](courses/AI201-deep-learning/README.md) → revisit [AI101](courses/AI101-machine-learning/README.md) for evaluation | A holdout comparison against a constant predictor and a gradient check. |
| 🎮 Reinforcement Learning | Probability and optimization *(Planned)* + [AI201](courses/AI201-deep-learning/README.md) → sequential decisions in [AI202](courses/AI202-reinforcement-learning/README.md) | Two policies whose ranking depends on the horizon. |
| 🤖 AI Systems & Agents | [AI201](courses/AI201-deep-learning/README.md) → Foundation models *(Planned)* → [AI301](courses/AI301-large-language-models/README.md) (decoder memory) + [CS302](courses/CS302-computer-networks/README.md) → [AI302](courses/AI302-ai-infrastructure/README.md) → [AI401](courses/AI401-agent-systems/README.md) | A serving budget, a tool trace and a stopping rule. |

## 📓 Interactive Notebooks

Open the [DS101 notebook](notebooks/DS101-deadlines.ipynb) in Jupyter from the repository root or `notebooks/`. Change `deadline_ms` from 100 to 60. Which ranking changes? Which statistics stay fixed?

## 💻 Coding Assignments

[DS101 assignment and rubric](assignments/README.md) · Submit a table and at most 150 words. Show both p95 ranks, count timeouts and explain why a missing latency cannot be recorded as zero.

## 🧪 Hands-on Labs

Read the [mini-lecture and synthetic traces](labs/README.md), then run the [plain Python lab](labs/deadlines.py) from the repository root with Python 3.11+:

```sh
python labs/deadlines.py
python -X utf8 -m unittest discover -s tests -p test_curriculum.py
```

<details>
<summary>Check your prediction after the first run</summary>

At 100 ms, A meets **9/10** deadlines and B meets **7/10**. B’s lower median (55 vs 77.5 ms) describes only its seven completed requests. At 60 ms the order reverses: A meets **2/10**, B **5/10**. These are invented traces, not measurements of real servers.

</details>

## 🚀 Educational Projects

[Map the deadline crossover](projects/README.md). Sweep 0–150 ms on the same attempts. Mark every interval where A wins, B wins or the services tie. Check that each success curve never decreases, then replace every completion in one trace with a timeout.

## 🗂️ Learning Resources

| Resource | Use it to |
| --- | --- |
| 📖 [Courses](courses/README.md) | Pick an objective and check preparation. |
| 📝 [Lecture notes](labs/README.md) | Work through the pilot’s quantiles and denominators by hand. |
| 📓 [Notebook](notebooks/DS101-deadlines.ipynb) | Change an assumption and rerun the calculation. |
| 💻 [Assignments](assignments/README.md) | Check a submission against a rubric. |
| 🧪 [Labs](labs/deadlines.py) | Reproduce a result offline. |
| 🚀 [Projects](projects/README.md) | Turn a single comparison into a sensitivity study. |
| 📚 [Reading library](resources/README.md) | Find [papers](paper/README.md), [textbooks](repo/bojieli-textbooks/README.md) and [reports](report/README.md). |
| 🗂️ [Repository library](repo/README.md) | Trace an implementation in [programming](repo/programming/README.md) or [AI infrastructure](repo/ai-infra/README.md). |

For further study, compare the [PhoneGo source card](repo/ai/mobile-agents/phonego.md) with its [workflow proposal](report/2026-11-19-phonego-mobile-agents.md), explore [multimodal research](research/multimodal/README.md) or read the [AI infrastructure working paper](paper/ai-infra/working-paper.md).

## 🛡️ P-Trust

[Open P-Trust](https://pengyi-p-trust.pengpengyi92.workers.dev/) · [Installation, usage and API](P-TRUST.md) · [Benchmark card](BENCHMARK_CARD.md) · [Security guidelines](SECURITY.md)

P-Trust is an applied trustworthy AI project. Use its [public self-inspection](docs/reports/self-inspection-2026-09-09.md) to trace a finding back to the code and identify what remains unknown at runtime. Inspection is static and read-only. **A static finding is not a safety certification** or permission to run inspected code.

## 📅 Roadmap

| Stage | What would count as progress |
| --- | --- |
| Now | Replay DS101 independently and report any difference in the counts or interpretation. |
| Next | [CS102](courses/CS102-programming/README.md): test a parser on malformed rows. [AI302](courses/AI302-ai-infrastructure/README.md): turn the queue outline into a lab with fixed arrivals. |
| Later | Connect reviewed lessons into projects. Reserve **Complete** for courses reviewed against the full template. |

## 💬 Education Community

**Welcome to P-CSDSAI.** Bring a question you got stuck on, a teaching example or a result you could not reproduce. Students, educators, researchers, engineers and AI agents are welcome.

[Join the original discussion](https://github.com/pengpengyi92/p-csdsai/discussions/1) · [Ask a question](https://github.com/pengpengyi92/p-csdsai/discussions/categories/q-a) · [Browse discussions](https://github.com/pengpengyi92/p-csdsai/discussions) · [Open issues](https://github.com/pengpengyi92/p-csdsai/issues)

| Community | A question to bring |
| --- | --- |
| 💻 Computer Science | How do algorithms, software design and computer architecture affect the same program? |
| 📐 Mathematics | Which linear algebra, probability or optimization step needs a worked example? |
| 📊 Data Science | Which observation disappears in a join or a visualization? |
| 🧠 Machine Learning | What baseline makes an evaluation informative? |
| 🧬 Deep Learning | Which gradient or tensor shape explains a model failure? |
| 🎮 Reinforcement Learning | When does a different horizon change the best policy? |
| 🤖 Artificial Intelligence | How do agents, infrastructure and inference choices affect latency and reliability? |
| 🎓 Open Education | What would make a lecture, assignment or AI tutorial easier to reproduce? |

Share a [paper](https://github.com/pengpengyi92/p-csdsai/discussions/categories/paper), [repository](https://github.com/pengpengyi92/p-csdsai/discussions/categories/repo), [project](https://github.com/pengpengyi92/p-csdsai/discussions/categories/project), [report](https://github.com/pengpengyi92/p-csdsai/discussions/categories/report) or [website](https://github.com/pengpengyi92/p-csdsai/discussions/categories/website). The [open call](https://github.com/pengpengyi92/p-csdsai/issues/10) collects AI papers, projects and experiment ideas.

## 🤝 Contributing

**English and Chinese contributions are welcome.** Develop an outline, write lecture notes or a derivation, submit a notebook, coding assignment, reproducible lab or project tutorial, or improve an article, resource link, translation or accessibility.

1. Search existing discussions and issues. For a concrete change, state the learner’s question and expected outcome.
2. Use the [course template](curriculum/COURSE_TEMPLATE.md). Define symbols, units and assumptions. Cite public sources and check licenses.
3. Open a focused pull request with a minimal example, tool versions, expected and observed results, and limitations. Include a plain-text route and a test that can fail.

Follow [AGENTS.md](AGENTS.md) and [SECURITY.md](SECURITY.md). Obtain human authorization before posting AI-assisted work. Use synthetic or authorized examples, never private materials or credentials. Report security findings privately.

## 🌐 Related Projects

| Project | Mission | What belongs there |
| --- | --- | --- |
| [P-Research](https://github.com/pengpengyi92/p-research) | Discover · Review · Discuss | Open AI Research Commons: literature reviews, paper libraries, research questions and scientific discussion. |
| [P-ML](https://github.com/pengpengyi92/P-ML) | Build · Measure · Optimize | Open AI Systems & Machine Learning Research Lab: model implementations, infrastructure, inference, agents and benchmarks. |
| [P-CSDSAI](https://github.com/pengpengyi92/p-csdsai) | Learn · Teach · Practice | Open CS, data science and AI education: courses, mathematical explanations, assignments, notebooks and projects. |

## 📜 License

[MIT](LICENSE) · [Visual asset provenance](docs/assets.md). Linked works retain their own licenses.
