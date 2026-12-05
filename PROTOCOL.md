# Do LLMs Have ADHD? — Experimental Protocol (v0.1, design only)

**Status: DESIGN. No experiments have been run. Nothing below is a result.**

## 0. Reframing the question
"Does a model have ADHD" is not answerable literally (ADHD is a clinical diagnosis defined by impairment in a human life). The scientific question is:

> **Do LLMs show an ADHD-like *cognitive-control phenotype* — a coherent, state-dependent, treatment-responsive pattern of inattention, impulsivity and performance variability — that is dissociable from general capability?**

Three requirements make this a real test rather than an analogy:
1. **Coherence** – the behaviours cluster into factors (inattention vs. hyperactivity-impulsivity) as in humans, not just a bag of unrelated failure modes.
2. **Dissociation** – the pattern is not explained by overall capability, context length, or prompt sensitivity.
3. **Treatment response** – interventions that help humans with ADHD have analogous, predicted effects (including the clinically distinctive *state-dependence* and *variability* signatures).

## 1. Prior work — see `lit/NOVELTY_MATRIX.md` and `lit/SEARCH_LOG.md`
**Update after partial audit:** a human-referenced LLM cognitive battery (Go/NoGo, Stroop; CogBattery/CogArena arXiv 2607.24999) and executive-function studies (Dentella et al. 2504.02789) already exist, so the battery itself is NOT the contribution. The unclaimed pieces appear to be stop-signal/SSRT, vigilance decrement, ex-Gaussian/lapse variability, load×stimulation state-dependence, ADHD-specific treatment response, and lapse-predicting internal signatures. Audit is snippet-level and incomplete (OpenAlex/arXiv unreachable).

### (original preliminary notes)
- LLMs *simulating* ADHD personas / questionnaires: Chiappone et al. 2026 (arXiv 2601.15319); "Stable Personas" (arXiv 2601.22812). Measures role-play, not intrinsic control.
- Distraction by irrelevant context: Shi et al. 2023 (GSM-IC, arXiv 2302.00093); GSM-DC (arXiv 2505.18761).
- General cognitive-psych phenotyping: CogBench (arXiv 2402.18225).
- Informal essays mapping LLM failures to ADHD (not empirical).
- **Not yet checked:** lost-in-the-middle, agent drift, sycophancy/impulsive-answering literature, stop-signal/Go-NoGo applied to LLMs, "mind-wandering" in LLMs, steering-vector work. A proper audit (Semantic Scholar/OpenAlex/arXiv, forward+backward citations, alternative terms: "response inhibition", "cognitive control", "executive function") must precede any novelty claim.
- Tentative gap: no one (to my search) has run a *clinical-paradigm battery with human reference data, factor analysis, state manipulation, treatment-analog and mechanistic tests* on LLMs intrinsically.

## 2. Design: the Cognitive-Control Battery (CCB)
Adapt gold-standard human paradigms to text/agent form. Each yields a clinically meaningful metric.

| Domain | Human paradigm | LLM adaptation | Metric |
|---|---|---|---|
| Sustained attention | Continuous Performance Test | Stream of N items (hundreds–thousands of turns/tokens); respond only to target rule | omissions, d′, vigilance decrement over time-on-task |
| Response inhibition | Go/No-Go, Stop-Signal | Prepotent response made habitual by many examples, then rare "withhold/override" cues; stop signal arrives mid-generation (streaming cutoff or mid-prompt instruction change) | commission errors, SSRT |
| Interference control | Stroop/Flanker | Conflicting instruction vs. content; semantic flankers | congruency cost |
| Distractibility | Irrelevant-context (GSM-IC style) with *graded, structured* distractors | salience-matched distractors (topical, instruction-like, emotionally loaded) | accuracy drop, distractor-capture rate |
| Working memory | n-back, digit span with interference | in-context n-back with interleaved noise | accuracy vs. load |
| Delay/reward | Delay discounting | Choose small-now vs. large-later reward in agentic scenarios (e.g., "ship quick patch" vs. "do full fix" with explicit payoffs) | discount rate k |
| Intra-individual variability | RT variability (ex-Gaussian τ — the most robust ADHD marker) | Variability of *correctness / latency / logprob* across repeated identical-difficulty trials; token-latency as RT analogue; ex-Gaussian fits on reasoning-length or logprob-margin | τ, CV, "lapse" rate (rare catastrophic failures) |
| Self-report | CAARS / ASRS | Administer as a *separate, labelled* measure | Compare self-report vs. behaviour (insight gap) — never used as primary evidence |

Human reference: published/open normative data for each paradigm (e.g., public CPT/SST datasets, meta-analytic effect sizes for ADHD vs. controls — to be sourced and logged in `data/PROVENANCE.md`).

## 3. Hypotheses (preregister before running)
- **H1 Factor structure.** Across models × conditions, CCB metrics load on ≥2 factors resembling inattention and impulsivity (CFA/EFA, parallel analysis). *Null:* single general-capability factor or unstructured.
- **H2 Dissociation.** After regressing out capability (benchmark composite, parameter count, context window), residual "ADHD-like load" retains reliable between-model variance (ICC > 0.5 across task variants). *Null:* residual ≈ noise.
- **H3 Variability signature.** Models show heavy-tailed performance distributions (large ex-Gaussian τ / lapse rate) beyond a matched-accuracy stochastic baseline (same mean accuracy, i.i.d. Bernoulli). *Null:* variability explained by sampling temperature alone.
- **H4 State dependence.** Deficits grow with time-on-task/context load and shrink with high stimulation (novel, high-stakes, or interleaved-variety tasks) — the "interest-based attention" pattern of ADHD, versus the monotone degradation expected from pure context-length effects. Tested by crossing load × stimulation.
- **H5 Treatment analogue.** Scaffolds (externalised checklists/"executive scaffolding", task chunking, explicit inhibition cues, reward framing) improve the *ADHD-like* metrics more than matched-effort control interventions, and the benefit is larger in high-load/low-stimulation conditions. Include pharmacologic analogues at inference: temperature/top-p sweeps and activation steering.
- **H6 Mechanism.** Lapses are preceded by measurable internal signatures (attention-entropy shifts, attention drift to distractor tokens, SAE features for off-task content) in open-weight models; steering them causally changes lapse rate. *Null:* no predictive internal signature.
- **Competing explanations:** (a) general capability/scale; (b) prompt/format sensitivity; (c) instruction-following gaps from RLHF (sycophancy, eagerness to answer); (d) tokenisation or positional artefacts; (e) benchmark contamination; (f) anthropomorphic over-reading. Each has a dedicated control (§5).

**Disconfirmation criteria (fixed in advance):** H1 fails if one factor explains >60% variance and a 2-factor model doesn't fit better (ΔBIC < 10). H2 fails if capability explains >85% of between-model variance. H3 fails if τ is within the Bernoulli-baseline 95% interval. Overall claim "ADHD-like phenotype" is **not** supported unless H1, H2 and (H4 or H5) hold. A negative outcome is reported as a finding ("LLM failure modes are not ADHD-structured").

## 4. Sampling
- **Models (≥12):** open-weight families at several scales (e.g., Llama, Qwen, Mistral, Gemma; ≥3 sizes each) for mechanistic work + several closed frontier models for behaviour; base vs. instruct vs. reasoning variants of the same family (tests the RLHF explanation).
- **Units:** simulation (sim/validate.py) shows 12 models gives only ~25% chance of recovering a true 2-factor structure; need ≳50 units (model×size×variant) for ~90%. Treat non-independence honestly.
- **Trials:** ≥ 500 per paradigm (sim: ~200 needed for ~12% error on the slow-tail parameter τ) per condition per model, ≥ 5 seeds/temperatures, fixed difficulty-matched item banks with held-out private variants (contamination control). Power analysis by simulation before launch (target 0.9 power for d = 0.3 on factor scores).
- **Exclusions:** models failing a *competence screen* (can't do the task with no distraction/load ≥ 90%) are excluded from that paradigm.

## 5. Controls
- **Capability matching:** compare at matched baseline accuracy.
- **Stochastic null:** i.i.d. resampling baseline for variability metrics.
- **Format controls:** ≥5 paraphrased prompt templates per task; random-effects for template.
- **Neutral-length control:** pad context with *task-relevant* filler vs. *irrelevant* filler to separate length from distraction.
- **Positive control:** a model deliberately perturbed (high temperature, truncated context, attention-head ablation) must score as "impaired" — validates sensitivity.
- **Negative control:** a deterministic rule-based agent must score ≈ perfect.
- **Placebo intervention:** matched-length scaffold with no informational content.
- **Role-play contamination check:** never mention ADHD in task prompts; self-report instruments run in separate sessions.
- **Known-result reproduction:** reproduce GSM-IC distractor effect and lost-in-the-middle before trusting the battery.

## 6. Analysis
Mixed-effects models (model, template as random effects); EFA/CFA on standardized metrics with bootstrap CIs; ex-Gaussian fitting; Bayes factors for nulls; multiple-comparison control (Holm); equivalence tests (TOST) for claimed absences; all analyses preregistered (OSF), deviations logged. Sensitivity: leave-one-family-out; alternate factor extraction methods.

## 7. Phases & decision gates
1. **Week 1–2 – Audit & prereg:** full literature/novelty audit; finalize hypotheses; power sims. *Gate: gap confirmed, else pivot (e.g., to H6 mechanism-only or the treatment-analogue question).*
2. **Week 2–4 – Build CCB** (pip-installable harness, versioned item banks); reproduce known results. *Gate: positive/negative controls behave.*
3. **Week 4–7 – Run** on pilot (3 models), check reliability (test–retest, ICC), then full run.
4. **Week 7–9 – Analysis (H1–H5), adversarial review** by a separate reviewer + human outside the team.
5. **Week 9–12 – Mechanistic H6** on open-weight models; write-up.

## 8. Ethics, limits, honesty
- No claim of model consciousness, suffering or clinical diagnosis. "ADHD-like" is a *measurement framework*, a phenotype analogy.
- Closed-model results are version-dated and may not replicate after updates.
- Risk: the phenotype may simply reflect capability/instruction-tuning artefacts — the design is built to detect that.
- Stigma: avoid language that pathologises human neurodivergence; consult people with ADHD on framing.

## 9. Repo plan
```
README.md  PROTOCOL.md  prereg/  lit/NOVELTY_MATRIX.md  data/PROVENANCE.md
ccb/ (tasks, harness, scoring)  analysis/  results/  logs/  review/ADVERSARIAL.md
```

## 10. Why this could matter
If H1–H5 hold: a validated, scalable *cognitive-control profile* for LLMs and agents (predicting long-horizon agent failure), plus an empirical bridge between psychiatry's variability/state-dependence findings and transformer mechanics. If they fail: a clean negative result showing LLM unreliability is not ADHD-structured, which corrects a popular metaphor.
