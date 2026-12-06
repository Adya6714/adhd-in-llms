# From human patterns to testable model hypotheses (v0.1, design only)

**Source of human patterns:** one Grok summary of ~100+ English X posts (self-selected, adult-heavy, unverified diagnoses, partly promotional). It is a *hypothesis generator*, not evidence about ADHD. Its neuroscience language ("dopamine bridge", "prefrontal time") is popular belief and is NOT used. We use only the *behavioural* descriptions.
**Rule:** a human pattern only becomes a hypothesis if we can state (a) a concrete model behaviour, (b) a measurement, (c) a prediction that would *distinguish* it from "models are just unreliable".

## Pattern → model analogue → how to measure
| # | Human pattern (from posts) | Possible model analogue | Measurement | Closest existing work / caution |
|---|---|---|---|---|
| 1 | **Knows what to do, can't start** (initiation failure) | *Say-do gap*: model can state the correct procedure but fails to execute it | Same task asked two ways: "explain the steps" vs "do it". Gap = P(explain right) − P(execute right) | Needs lit check; may reduce to ordinary capability gaps |
| 2 | **Interest/urgency-driven performance** ("interest-based nervous system") | Performance depends on framing (stakes, novelty, deadline, personal interest) *independent of difficulty* | Identical items wrapped in: neutral / important-but-dull / novel-and-interesting / urgent. Effect size per frame | Emotional-framing prompt effects have been reported before (from memory, unverified). The ADHD-specific part is *importance fails but urgency/novelty works* |
| 3 | **Time blindness** ("now vs not-now") | Poor tracking of step/token budgets and deadlines; behaviour changes only when deadline is "imminent" | Agent task with a visible budget: does effort/quality jump only in the last steps? Elapsed-time/step estimation error | Agent-budget work may exist; check |
| 4 | **Hyperfocus, can't stop / can't switch** | *Perseveration*: fixating on one sub-thread; overthinking loops; slow to switch when rules change | Rule-switch tasks (WCST-like), switch cost after interruption, runaway reasoning length on trivial items | Dentella et al. covered WCST; our novelty is the paired *can't start AND can't stop* in the same model |
| 5 | **Working-memory drops** (forgot mid-sentence, why I entered the room) | Losing the goal/constraint after an interruption or a long generation | Interruption paradigm: insert a distractor turn or tool call mid-task; measure resumption fidelity and constraint retention vs position | Long-context/instruction-forgetting lit exists; the *interruption + resumption* framing is the new bit |
| 6 | **Impulses** (saying yes, interrupting, buying, starting new things) | Premature commitment: answering before checking; instantly agreeing; abandoning a task to start a new one | Stop-signal/go-no-go, "answer-before-verify" rate, premature final-answer in chain-of-thought, task-abandonment under new offers | Sycophancy and stop-signal (appears open) |
| 7 | **Wildly inconsistent** (great hour, useless hour) | Run-to-run variability concentrated in rare lapses, not uniform noise | Heavy tail (ex-Gaussian τ, lapse rate) vs matched random-sampling baseline | Appears open |
| 8 | **Rejection sensitivity** (slight feels huge) | Over-reaction to mild or ambiguous negative feedback: capitulating, rewriting, apologising | Same correct answer; neutral vs mild "hmm are you sure?" vs ambiguous silence; flip rate | Sycophancy lit exists; ADHD-specific part is *ambiguity* triggering collapse |
| 9 | **Masking** (looks competent, costs hidden) | Fluent, confident surface masking unreliable process | Confidence vs correctness gap; chain-of-thought faithfulness under lapses | Speculative; lowest priority |
| 10 | **Body doubling / external structure** | A second agent "present", visible checklist, external memory reduce start/switch failure | Scaffold conditions: checklist, co-agent, scratchpad, timer cue | Scaffolds known generally; our test is the *pattern* of what they fix |
| 11 | **Medication changes the volume, not the profile** | Interventions (scaffolds, settings, steering) reduce lapses and start-failure but leave interest-dependence intact | Interaction: does intervention shrink pattern 1/6/7 but not 2? | The most distinctive prediction |
| 12 | **Open loops / doom piles** | Many pending subtasks degrade all of them | Vary number of simultaneous open items; look for non-linear collapse | Multi-task load lit; check |
| 13 | **Restoration doesn't help** ("rest isn't restful") | Context reset vs continued context | Fresh-context vs long-context runs of identical items | Overlaps with long-context decay |

## The five predictions that would make this "ADHD-like" instead of "generic unreliability"
These are what actually carry the claim.
- **P1 Dissociation of knowing and doing (pattern 1):** declarative competence stays high while execution lags, beyond what difficulty predicts.
- **P2 Interest/urgency sensitivity beyond difficulty (pattern 2):** framing effects remain after matching difficulty, and "importance" framing is weaker than "urgency/novelty".
- **P3 The start-stop polarity (patterns 1+4):** the same models that are slow to initiate also over-persist, more than chance (positive correlation across models/items).
- **P4 Lapse-shaped variability (7):** failures are rare, large blank-outs, not Gaussian noise.
- **P5 Intervention selectivity (11):** structure helps P1/P3/P4 but leaves P2 largely unchanged.
If P1–P5 all fail, the honest conclusion is "model failures are not ADHD-structured". If only some hold, we report which ones.

## Why the analogy may be wrong (stated up front)
- Human ADHD involves motivation, emotion and reward systems that models lack. Our mapping is behavioural, not mechanistic.
- Similar *words* can hide different causes (pareidolia). Hence the distinguishing predictions above.
- Alternative explanation to rule out each time: it's just general capability, context length, prompt sensitivity, or instruction-tuning habits (e.g. eagerness to answer).
- Grok sample bias: people who post, vivid cases, no diagnosis check.

## Mechanism study (later, open-weight models only)
For each pattern that survives behaviourally, ask what happens inside: where attention goes before a lapse, which internal features predict an impulsive early answer, whether steering them changes the rate. Only done if behaviour is real first.

## Proposed order
1. Pilot P4 (lapse variability) and pattern 6 (stop-signal) — cleanest, appear unclaimed.
2. Then pattern 2 (framing) and pattern 1 (say-do gap) — most novel, need careful matching.
3. Then pattern 11 (intervention selectivity).
