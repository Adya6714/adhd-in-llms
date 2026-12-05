# Plain-English progress report #1

## Where we are
Nothing here has been tested on a real language model yet. This sandbox can't reach Hugging Face or arXiv and has no graphics card (GPU), so I built and checked the *measuring tools* first. Everything below is from **simulated fake subjects**, not LLMs.

## What I built
- `ccb/metrics.py` – the scoring formulas (explained below).
- `ccb/tasks.py` – generators for two tests: a "press only for the rare target" test and a "stop yourself mid-action" test.
- `ccb/mock_agents.py` – fake subjects with known, dialled-in flaws, so I can check my scoring catches them. (Like testing a bathroom scale with a known 5 kg weight.)
- `tests/` – 5 automatic checks. All pass: the code recovers the true values I planted.
- `sim/validate.py` – the two simulations below. Output in `results/`.

## What the simulations say (and why it matters)
1. **How many trials per model?** To measure a model's "slow tail" (see glossary) to within ~12% I need about **200 trials per model**; 50 trials gives ~33% error, which is useless. Plan: ≥500 trials per test.
2. **How many models?** I want to test whether the flaws come in two families (attention-type and impulsivity-type). With **12 models, the method finds the true two families only 25% of the time**. It needs ~**50 independent units for ~90%**. So a "12 models, factor analysis" plan would be underpowered. Fix: use many more units (model sizes, base vs chat versions, checkpoints), and say honestly that they aren't fully independent. Caveat: my simulation assumes clean, strong signals, so real data will likely need *more*.

## Glossary (no jargon left behind)
- **ADHD-like phenotype:** a pattern of behaviour that resembles ADHD (easily distracted, acts before thinking, wildly inconsistent). We're NOT claiming a model "has" a medical condition.
- **Continuous Performance Test (CPT):** a long, boring stream of items where you must react only to a rare target. Tests staying focused.
- **Vigilance decrement:** getting worse the longer the boring task goes on.
- **Go/No-Go:** react to most items (go) but hold back on a few (no-go). Mistakes of reacting when you shouldn't = *impulsivity*.
- **Stop-signal task:** you've already started to react, then a signal says "stop!". Measures how fast you can cancel.
- **SSRT (stop-signal reaction time):** the estimated time your "stop" takes. Longer = worse self-control. Can't be seen directly, so it's estimated from how often you fail to stop.
- **d′ (d-prime):** a score of how well you tell targets from non-targets, correcting for just guessing "yes" a lot.
- **Ex-Gaussian / tau (τ):** response times usually look like a bell curve with a long tail of very slow answers. τ measures that tail. In people with ADHD the tail is longer, the most consistent lab marker. For LLMs there are no reaction times, so we'd use a stand-in such as answer-confidence margin or answer length. **Open question we need to validate.**
- **Lapse:** a rare total blank-out, a wildly wrong or slow response among otherwise fine ones.
- **Factor analysis:** a statistical method that checks whether many measurements are really driven by a few hidden causes (e.g. "attention" and "impulsivity").
- **Parallel analysis:** a safety check for how many hidden causes are real vs random noise.
- **Statistical power:** the chance an experiment detects an effect that truly exists. Low power = you'd miss real things.
- **Positive / negative control:** a test where you *know* the answer (a deliberately broken model should score as impaired; a perfect rule-follower shouldn't) to prove the measuring tool works.
- **Open-weight model:** a model whose files you can download and look inside (needed to study internals). Closed models (via API) only allow behaviour tests.

## What I need from you (when you're ready)
1. **Hugging Face / models:** the sandbox blocks huggingface.co and has no GPU. Options: (a) allow `huggingface.co` in this environment's network settings, but with only 4 CPUs and no GPU we can only run tiny models (≈0.5-1.5B parameters) slowly; (b) run the harness on your own machine or a rented GPU (Colab/Kaggle/cloud); (c) give API access for closed models. Tell me which; (b) is the best for real results.
2. **arXiv access** (or pasted text) so I can read the 5 key papers.
3. Comments on the glossary and which claims feel unclear or silly. Please push back.

## Next steps (small parts)
- A: write the LLM adapter (a thin layer that sends a task trial to any model, local or API) + dry-run with a fake model.
- B: pick the stand-in for "reaction time" in LLMs and test it on a tiny model once reachable.
- C: finish the audit once papers are readable; adversarial review.
