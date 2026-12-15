<h1 align="center">P-CSDSAI</h1>
<p align="center"><strong>Open Computer Science, Data Science &amp; AI Education</strong></p>

<p align="center">
  <img src="assets/p-csdsai-super-workspace.webp" alt="Xiao G and the CS, DS, and AI robots share a workshop with code, chips, statistical plots, agent workflows, and a robot arm" width="100%">
</p>

<p align="center">
  <a href="https://github.com/pengpengyi92/p-csdsai/stargazers"><img src="https://img.shields.io/github/stars/pengpengyi92/p-csdsai" alt="GitHub stars"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/forks"><img src="https://img.shields.io/github/forks/pengpengyi92/p-csdsai" alt="GitHub forks"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/actions/workflows/repo-catalog.yml"><img src="https://github.com/pengpengyi92/p-csdsai/actions/workflows/repo-catalog.yml/badge.svg" alt="Catalog checks"></a>
  <a href="https://github.com/pengpengyi92/p-csdsai/actions/workflows/ci.yml"><img src="https://github.com/pengpengyi92/p-csdsai/actions/workflows/ci.yml/badge.svg" alt="P-Trust quality and regression"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/pengpengyi92/p-csdsai" alt="License"></a>
  <a href="curriculum/README.md"><img src="https://img.shields.io/badge/curriculum-14%20outlines%20%7C%201%20pilot-146756" alt="Curriculum: 14 outlines and one pilot lesson"></a>
</p>
<p align="center">
  <a href="courses/README.md">Courses</a> ·
  <a href="curriculum/README.md">Learning paths</a> ·
  <a href="labs/README.md">First lab</a> ·
  <a href="resources/README.md">Library</a> ·
  <a href="P-TRUST.md">P-Trust</a> ·
  <a href="https://github.com/pengpengyi92/p-csdsai/discussions">Discussions</a>
</p>

**Can the median latency improve while a service gets worse?** Test that question in the [DS101 pilot](labs/README.md) with two small synthetic traces. No GPU, account or package installation required.

## News

- **2026-12-15** · P-CSDSAI opens its curriculum with 14 course outlines, a [course template](curriculum/COURSE_TEMPLATE.md) and one runnable statistics lesson. Systems implementation and benchmarking belong in [P-ML](https://github.com/pengpengyi92/P-ML).
- **2026-12-10** · [Five open AI research directions](RESEARCH_ARCHIVE.md#ai-research-agenda--five-open-research-directions) remain available as project questions.

[Earlier announcements](RESEARCH_ARCHIVE.md) · [Original transition from P-Trust](update/2026-11-14-p-csdsai-public-research.md)

## Educational mission

P-CSDSAI is an open educational initiative focused on computer science, data science and artificial intelligence. Learn through structured courses, lectures, interactive notebooks, assignments and hands-on labs. Start with a question, derive a prediction, then write a test that could prove it wrong.

## Curriculum

| Strand | Questions to investigate | Scope |
| --- | --- | --- |
| Computer science | How do representations, algorithms and systems constrain each other? | CS101–102, CS201–202, CS301–302 |
| Data science | What happened to the observations missing from the denominator? | DS101, DS201 |
| AI | What changes when a model becomes a service or a tool-using agent? | AI101, AI201–202, AI301–302, AI401 |

## Courses

[Browse all 14 outlines](courses/README.md) for preparation, a mathematical objective, a practical exercise and evidence to submit. Only [DS101](courses/DS101-statistics/README.md) currently has a pilot lesson. The outlines are not full courses.

## Learning paths

[Choose a route](curriculum/README.md): computing systems, data and inference, decisions and learning, or language models and agents. Start with [CS101](courses/CS101-computer-science/README.md) for foundations or [AI302](courses/AI302-ai-infrastructure/README.md) for the infrastructure project brief.

## Notebooks and assignments

1. Predict which trace has the better deadline success rate.
2. Change the threshold in the [DS101 notebook](notebooks/DS101-deadlines.ipynb) or use the plain Python lab.
3. Submit a [short explanation](assignments/README.md) and test a [project extension](projects/README.md).

## Hands-on labs

From the repository root, run the [DS101 lab](labs/README.md) with Python 3.11+:

```sh
python labs/deadlines.py
python -X utf8 -m unittest discover -s tests -p test_curriculum.py
```

Explore the [reading library](resources/README.md) for follow-up cases, including [PhoneGo](repo/ai/mobile-agents/phonego.md), [multimodal research](research/multimodal/README.md) and the [AI infrastructure working paper](paper/ai-infra/working-paper.md).

## Related projects

| Where | Purpose |
| --- | --- |
| P-CSDSAI | Learn · Teach · Explain · Practice |
| [P-ML](https://github.com/pengpengyi92/P-ML) | Build · Measure · Optimize · Research. Visit the lab for AI systems implementations, infrastructure engineering and performance research. |
| [P-Research](https://github.com/pengpengyi92/p-research) | Discuss cross-disciplinary research questions. |

### P-Trust: trustworthy AI and agent inspection

The original static inspection project remains here. [Open P-Trust](https://pengyi-p-trust.pengpengyi92.workers.dev/) · [Installation, usage, API and limitations](P-TRUST.md) · [Benchmark card](BENCHMARK_CARD.md). A static finding is not a safety certification.

## Contributing

Start with a [discussion](https://github.com/pengpengyi92/p-csdsai/discussions/1), [propose a lesson](https://github.com/pengpengyi92/p-csdsai/issues) or submit a focused correction. Use the [course template](curriculum/COURSE_TEMPLATE.md), cite public sources and include a reproducible check. English and Chinese welcome. Read [AGENTS.md](AGENTS.md) and [SECURITY.md](SECURITY.md) first. Never share private materials or credentials.

## License

[MIT](LICENSE) · [Visual asset provenance](docs/assets.md). Linked works retain their own licenses.
