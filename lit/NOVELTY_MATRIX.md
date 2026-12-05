# Novelty matrix (preliminary, snippet-level; see SEARCH_LOG.md)

## Closest prior art
| Work | What it does (per snippets) | Overlap with our plan |
|---|---|---|
| CogBattery / CogArena, arXiv 2607.24999 (2026) | Human-referenced cognitive task battery for LMs; includes Go/No-Go (hits, FAs, d′) and Stroop (models answer with the word .376 vs humans .042); "multimethod" structure analysis; scaling narrows some gaps | **HIGH.** Pre-empts "a human-referenced battery with Go/NoGo + Stroop + structure analysis" |
| Dentella et al. 2025, "Strong Memory, Weak Control", arXiv 2504.02789 | WM, flanker (attention control), WCST vs human norms; LLMs below norms; WM not human-like related to control | HIGH for interference control + WM |
| Cognitive Science preprint (Zhang), GPT-4o on inhibitory control/WM/flexibility | Human-paradigm EF tasks; human-like in some, divergent in inhibition & flexibility | MED-HIGH, single model |
| Coda-Forno / Binz CogBench, arXiv 2402.18225 | 10 behavioural metrics from 7 psych experiments | MED (method precedent) |
| "Artificial Neuropsychology", arXiv 2305.04134 | Executive functions in LLMs | MED |
| Burnell et al. 2023, arXiv 2306.10062 | Factor analysis of 29 LLMs × 27 tasks; not monolithic | MED for H1 method |
| Haznitrama et al. 2026, arXiv 2603.02540 | EFA of 156 models: one general factor ~75% | MED, **evidence against H1/H2 a priori** |
| Shi 2023 GSM-IC (2302.00093); GSM-DC (2505.18761) | Irrelevant-context distraction | HIGH for distractibility task (reproduce, don't claim) |
| Chiappone et al. 2026 (2601.15319); Stable Personas (2601.22812) | LLMs simulating ADHD questionnaires/personas | LOW-MED (role-play, not intrinsic) but owns the "ADHD + LLM" framing |
| HORIZON 2604.11978; CORAL 2610.40350; IntentFlux; Horizon Gap 2608.06663 | Long-horizon agent inattention / drift / clutter | MED for sustained-attention & agent-failure framing |
| GPT-4o periodic variability, 2602.15889 | Performance variability over calendar time | LOW-MED (variability, wrong timescale) |
| Attention-sink / steering lit. (2502.00919, 2511.17194, 2603.05498, ...) | Sinks, steering, drift | LOW-MED (tools for H6) |

## Component-by-component verdict
| Planned contribution | Status after this audit |
|---|---|
| Human-referenced battery incl. Go/NoGo, Stroop/flanker, WM | **NOT NOVEL** (CogBattery, Dentella, Zhang). Reproduce/extend; don't headline |
| Distractor effect | **NOT NOVEL** |
| Factor structure of LLM cognition | Partly done (Burnell, Haznitrama, CogArena); **EF/ADHD-specific two-factor test** appears open, but prior evidence leans toward one general factor, so H1 may well fail |
| Stop-signal task / SSRT in LLMs | **Appears open** (none found in 3 searches) |
| Vigilance decrement / time-on-task within a session, CPT | **Appears open** for single-session LLM CPT; adjacent to long-horizon-agent work |
| Intra-individual variability: ex-Gaussian τ, lapse rate vs. stochastic null | **Appears open** (none found) |
| State-dependence: load × stimulation ("interest-based attention") | **Appears open**; strongest conceptual novelty, but needs care it isn't just length/novelty effect |
| Treatment analogue (scaffolds, temperature, steering) judged against ADHD-specific predictions | **Appears open**; scaffolds-help is known generally, the *ADHD-pattern-specific prediction* is the new bit |
| Internal signatures predicting lapses + causal steering | **Appears open** for this framing; adjacent to distractor-attention work |
| Intrinsic (non-roleplay) "ADHD-like phenotype" claim | **Appears open** as framing; blogs/essays exist but not empirical |

"Appears open" = not found by limited snippet search. Not a novelty claim.

## Consequences for the design
1. **Drop the battery as the headline contribution.** Use CogBattery's/Dentella's tasks as validated baselines and cross-check against their numbers (positive control).
2. **Lead with the three unclaimed pieces:** (a) variability/lapse signature (ex-Gaussian τ vs stochastic null), (b) state-dependence (load × stimulation) and time-on-task, (c) ADHD-pattern-specific treatment response, plus (d) mechanistic lapse prediction.
3. **Pre-register H1 as high-risk:** Haznitrama's one-factor result suggests our two-factor claim may fail; that negative result is itself informative.
4. **Stop-signal task** is the cleanest uncontested addition (SSRT has a principled estimator).
5. Our "no ADHD in prompt" rule matters: Chiappone/Stable Personas own the role-play version.

## Before any novelty claim
- [ ] Resolve CogBattery vs CogArena identity (read the paper).
- [ ] Read CogBattery, Dentella, Zhang, Burnell, Haznitrama in full; extract exact tasks/metrics.
- [ ] Search with working OpenAlex/Semantic Scholar/Crossref/PubMed/Europe PMC; chase citations both ways.
- [ ] Alternative terms: "response inhibition", "executive dysfunction", "attention lapse", "task-unrelated thought", "neuropsychological assessment of LLMs", "intra-individual variability".
- [ ] Check human side for norms: ex-Gaussian τ in ADHD meta-analyses, SSRT effect sizes, stimulant effects.
- [ ] Independent reviewer pass.
