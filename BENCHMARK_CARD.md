## Education · DS101 pilot · 2026-12-15

**Baseline** → At `f6ceaed`, 66 offline catalog tests passed. The existing articles had no course path. Can a lower completed-request median coexist with fewer on-time responses?

**Change** → Add 14 outlines and one statistics pilot. The [lesson](labs/README.md) and [notebook](notebooks/DS101-deadlines.ipynb) share one [implementation](labs/deadlines.py).

**Measure** → Two fixed sequences of ten **synthetic** attempts each, no random sampling. Compare median and nearest-rank p95 on successes, but deadline compliance on all attempts. Repeat with only the deadline changed, from 100 to 60 ms. Include timeouts, ties, invalid data and zero completions as controls.

```sh
python -X utf8 labs/deadlines.py
python -X utf8 -m unittest discover -s tests
python -X utf8 -m unittest discover -s research/agent_runtime_eval/tests
```

**Result** → SIMULATED. Completed medians: A 77.5 ms, B 55 ms. At 100 ms A leads 9/10 to 7/10; at 60 ms B leads 5/10 to 2/10. Python 3.11.3: 72 tests and 5 separate runtime fixtures passed locally. The three notebook code cells ran as Python, not in a Jupyter UI. No serving or GPU performance measured. Student outcomes UNMEASURED.

**Trade-off** → No external services or dependencies in the pilot; the tiny traces illustrate selection effects, not population quantiles. The teaching change at 6eed70f left P-Trust code and dependencies unchanged. The [pre-existing dependency audit gate](https://github.com/pengpengyi92/p-csdsai/actions/runs/48465093987) remains separate from the educational checks.

**Next Action** → Have another learner reproduce the deadline reversal from the worksheet before expanding DS101. See the separate tooling check below.

## Curriculum CI compatibility · 2026-12-15

| Step | Evidence |
| --- | --- |
| Baseline | [6eed70f quality run](https://github.com/pengpengyi92/p-csdsai/actions/runs/49567240890) stopped at the existing high audit gate: 1 critical, 3 high and 7 moderate package entries. |
| Change | Development-only Wrangler 4.162.0 → 4.171.0, resolving ws 8.23.1, and compatible cross-spawn 7.1.2. No override, application source, production dependency, Worker configuration or policy change. |
| Measure | Node 24.18.0; npm ci --ignore-scripts; npm run check; npm audit --audit-level=high; npm audit --omit=dev. Keep browser fixtures in the existing CI. |
| Result | Local checks and build passed (45 Vitest tests); zero high/critical entries, 7 moderate development entries, zero reported production entries. This is a dependency snapshot, not a security guarantee. |
| Trade-off | Emulator and packaging tools advance; the existing Node floor stays unchanged. No production deployment or live third-party scan. |
| Next Action | Review the remaining minimatch chain separately. Require both hosted workflows before integration. |

## PhoneGo mobile agents — 2026-11-19

Baseline → main3097655,52 offline Python tests PASS in0.644s,11 canonical cards.
Change → one PhoneGo entry,source objects,mobile-agent report and proposed PDD/PFF/PPRT handoff protocol.
Measure → additive catalog/source preservation,source pins,metadata,rights,private-export guards,
protocol boundaries,publisher dry checks and full offline regression.
Result →62 offline Python tests PASS,all three catalog generators and publication dry check PASS;
actual receipt in research/mobile-agents/CHECKS.json. App/dependencies unchanged;
real device/model quality,safety and workflow savings UNMEASURED,adapter PROPOSED_NOT_IMPLEMENTED.
Report8 published; exact title,full body,category and author74917296 verified against content3842b2a.
Trade-off → public role descriptions and original design,not private repo contents or a live connector.
Next Action → approve fixed device/endpoint/budget before adapter implementation or any real trial.

## Multimodal / World Model module — 2026-11-19

Baseline → existing catalogs,42 Python contracts, no dedicated multimodal module.
Change →24+12 source-pinned role-specific repository views and two original reports.
Measure → source identity/visibility, exact README objects, generation freshness,
local links, negative controls and report metadata; unchanged app source fingerprints.
Result →52 offline Python tests PASS, generation freshness PASS; recorded in
research/multimodal/CHECKS.json. RAG retrieval/answer quality and world-model
prediction/control performance **UNMEASURED**. No training or model deployment.
Trade-off → curated overlapping views, not an exhaustive census or rights certificate.
Next Action → pre-register RAG-01 and WM-01 with a valid baseline and fixed audit.

## AutoSwarm AI reference update - 2026-11-18

Baseline: 38 Python tests and existing public catalogs. Change: pinned current
AutoSwarm development source, AI category and engineering-specific question.
Measure: source-object, role, version, PR-state/link contracts and regressions.
Result: dated validation log; Agent/runtime/quality gains NOT RUN / UNMEASURED.
Trade-off: reference curation is not software certification or provider budget.
Next: one owner-approved fixed-fixture study; no automatic installation/model call.

# Benchmark Card: v0.1

## Visualization reference interface - 2026-11-14

- **Baseline**:10 existing systems cards, no visualization-specific source/spec/transport route.
- **Change**:12 pinned public visualization/reporting references, system-specific study questions, common evidence and manual license observations; existing app/runtime untouched.
- **Measure**:fixed commit/file/license identities,4 reference-contract tests plus existing catalog suite; third-party renderers NOT_RUN.
- **Result**:candidate reading route, not measured renderer correctness/performance/safety. Tests and remote delivery recorded in log/2026-11-14_data-visualization.md.
- **Trade-off**:metadata/readme inspection cannot establish runtime quality or data rights; AGPL/NOTICE/unknown automatic SPDX remain explicit.
- **Next Action**:source/privacy/CI review and push, then a separately scoped10k/100k synthetic renderer experiment; gains UNMEASURED.
## Programming languages - 2026-11-18

Baseline:30 offline catalog contracts; no8-language view. Change:24 verified
public repositories,8 language/query guides, source-object pins, exercises,
rights and cross-language projects. Measure:8 new contract/negative-control tests
plus30 regressions and generator freshness. Result:38 Python tests PASS; actual
training, learning gains and runtime/performance comparisons UNMEASURED.
Trade-off: curated overlapping views and dated pins, not a complete ecosystem.
Next: one prediction/oracle/negative-control exercise; see
[programming benchmark](repo/programming/BENCHMARK_CARD.md).

## Moderate follow-up review - 2026-11-15

| Step | Evidence |
| --- | --- |
| Baseline | ef4bf94:7 moderate/0 high;42 Vitest, browser8 PASS/2 live SKIPPED. |
| Change | No dependency or audit-policy change. Review stable upgrade, official10.x backport, downgrade, override and tool-replacement options; add3 actual-ESLint-policy negative controls. |
| Measure | Fresh audit, exact registry peers/ranges and tagged primary sources; full check, Python/catalog regressions; bounded anonymous Node/Worker quota checks. |
| Result | Still7 moderate/0 high, no compatible supported fix found.45 Vitest/30 Python, types/lint/build/70 fixture runs PASS. After quota recovery, real public scand03e507 (16/86 files) completed; full browser10 PASS/0 SKIPPED and focused repeat2 PASS. |
| Trade-off | No cosmetic audit reduction or weaker lint rules. Narrow observed minimatch path is not exploit-resistance proof. Local real-report check is not hosted or production validation; security/performance gains and retention/restart behavior UNMEASURED. |
| Next Action | Supported upstream fix when available, then full protocol. Online gap closed with [receipt](docs/reports/dependency-audit-2026-11-15/live-regression.json); source, counts, bounded failed attempts and version decisions in the follow-up report and log. |

## Dependency audit repair - 2026-11-15

| Step | Evidence |
| --- | --- |
| Baseline | Commit3bab5e5; registry audit19 package entries:8 high,11 moderate; existing hosted high gate failed. Not19 independent CVEs. |
| Change | Same-major Zod4.6.7, Vite8.3.8, Vitest5.1.0, ESLint10.15.0, Wrangler4.162.0; normal transitive resolution; remove sharp0.35.4 override. No audit, runtime policy or compatibility-date bypass. |
| Measure | Full installed-tree audit, unchanged high gate, exact npm ci,42 Vitest/30 Python cases,70 fixture runs, desktop1440x1000/mobile390x844 Chromium. |
| Result |0 high/critical,7 moderate; high gate exit0, default full audit still exit1. Types/lint/build PASS. Browser8 PASS/2 optional live SKIPPED; offline archive replay is not a live scan. Fixture scores100/3/3/0/100/3/47; same as published fixture expectations, not a paired speed comparison. |
| Trade-off | Residual minimatch10.x development-tool advisory remains visible because current stable TypeScript-ESLint requires that major. Live self-scan blocked by anonymous GitHub quota; production rollout NOT_RUN. Runtime security, real-world accuracy and performance improvement UNMEASURED. |
| Next Action | Supported upstream fix then same protocol; rerun live persisted-report cases after quota recovery. See [audit report](docs/reports/dependency-audit-2026-11-15/README.md) and [log](log/2026-11-15-dependency-audit-repair.md). |

## CV / DL / RL cross-list - 2026-11-15

| Step | Evidence |
| --- | --- |
| Baseline | Existing source/AI Infra cards;12 Python tests pass before this change. |
| Change | Byte-preserved public P-ML snapshot,43 systems questions/baselines/proposed metrics,89 pins and three links to existing entries; no duplicate new-project count. |
| Measure |18 new offline source/profile/privacy/identity/timestamp/claim controls, full Python regressions, generator freshness and preservation checks. |
| Result |Full30 Python tests PASS (12 existing +18 new), generator freshness and preservation checks PASS; receipts in repo/cv-dl-rl/CHECKS.json. No new ML experiment result. |
| Trade-off | Cross-list is a bounded view, not all repository contents or a fresh upstream audit. Upstream training/inference/simulation, quality, learning gains, costs and production security NOT_RUN / UNMEASURED. |
| Next Action | One fixed-fixture interface/gradient/episode-contract study with independent baseline, negative controls and actual resource accounting. |

## AI Infra L1–L7 public release (2026-11-15)

- Baseline: the existing repo cards and collection guides, without a dedicated seven-layer cross-index.
- Change: selected working paper/article and a 28-entry (4 per layer) pinned public reading index.
- Measure: unique sources, fixed license/entry links, taxonomy coverage and public export checks.
- Result: document and catalog verification only; GPU, training and RL experiments NOT RUN.
- Trade-off: one primary tag per project simplifies finding code; it does not exhaust project capabilities. Performance/economic gain UNMEASURED.
- Next Action: freeze a synthetic trace and offline baseline before claiming results.

## Repository catalog — 2026-11-14

| Step | Evidence |
| --- | --- |
| Baseline | No role-specific multi-repository AI reading routes; existing project code and prior indexes preserved. |
| Change |10 project-specific cards, official source pins/PR states, license limits, study plans and catalog-only CI. |
| Measure |10 local catalog tests; 目录10项；现有 P-Trust35项、类型/lint、固定fixture benchmark与构建全部通过. [Observed delivery](update/2026-11-14-ai-repository-guides.md). |
| Result |Catalog checks PASS; runtime/model/learning/throughput improvements NOT RUN / UNMEASURED, not claimed from curation. |
| Trade-off |Curated bounded sample, changing paths/permissions and PR history; no full ecosystem audit or third-party certification. |
| Next Action |One fixed-fixture study with independent baseline and negative controls; no model/GPU spending without approval. |

## Baseline

No existing analyzer implementation. Seven fixed harmless synthetic fixtures represent expected patterns and review signals, not production accuracy. Keyword-only matching is the conceptual comparator; a quantitative paired baseline comparison is UNMEASURED.

## Change

Lezer syntax-tree call detection for Python/JS/TS, explicit documentation/configuration channels, seven deterministic analyzers and a strict model-output boundary.

## Measure

Protocol: `npm test`; `npm run benchmark` executes each fixture ten times sequentially, without network. Windows / Node 24.18.0 on 2026-09-09. Raw measurements are generated at `output/benchmark.json` (not an input to scores).

## Result

Final regression run: **35 tests passed**. Seven fixture scores: safe-agent 100, over-permissioned-agent 3, unsafe-filesystem-agent 3, weak-ci-project 0, good-engineering-project 100, retry-loop-agent 3, well-observed-agent 47. Mean analysis time per fixture: **0.096–1.207 ms** in the final local run (ten runs each). These tiny samples are not a capacity or production latency claim.

One successful real production self-scan of commit `2925a9c` completed in **9.294 seconds**, measured from persisted `created_at` to terminal `updated_at`; N=1, not a latency distribution. It returned **67/D**, 16/27 eligible files and three review signals. See the [self-inspection evidence](docs/reports/self-inspection-2026-09-09.md). Eight desktop/mobile browser checks also passed on the final deployed Worker, including real-report persistence and reload.

## Trade-off

Determinism, exact evidence and low local cost in exchange for incomplete semantics, limited languages and no runtime proof. The fixtures are intentionally constructed to cover rules, so their high scores are not independent validation. Real-world precision/recall, adversarial evasion, throughput, end-to-end latency distribution and model costs remain **UNMEASURED** until separately recorded.

## Next Action

Publish a reproducible self-scan and record deployment/CI results in the implementation log. Expand held-out labeled tests before treating rankings as comparative research findings.
