# Search log (2026-12-05)

**Audit status: PARTIAL / snippet-level.** Full texts were NOT read.

| # | Tool | Query (abridged) | Outcome |
|---|---|---|---|
| 1 | WebSearch | ADHD-like behavior LLM attention/impulsivity benchmark | Persona-simulation papers, CogBench; no intrinsic-ADHD benchmark seen |
| 2 | WebSearch | irrelevant context distraction GSM-IC / lost-in-middle / drift | GSM-IC, GSM-DC only |
| 3-6 | OpenAlex via reference-lookup MCP | 4 queries | **FAILED** (proxy 403). OpenAlex, Crossref, Semantic Scholar, PubMed, Europe PMC, bioRxiv, medRxiv, Google Scholar NOT searched |
| 7 | WebSearch (extended) | LLM Go/NoGo, stop-signal, delay discounting, Stroop battery | CogBattery/CogArena (arXiv 2607.24999) |
| 8 | WebSearch (extended) | LLM agents inattention / mind-wandering / drift | HORIZON, CORAL, IntentFlux, Horizon Gap survey |
| 9 | WebSearch | vigilance decrement / ex-Gaussian / lapses in LLMs | Only GPT-4o calendar-time periodicity (arXiv 2602.15889) |
| 10 | WebSearch | LLM stop-signal/go-no-go human comparison | "Strong Memory, Weak Control", Cognitive Science GPT-4o EF preprint |
| 11 | WebSearch | factor structure of LLM executive function | Burnell 2023, Haznitrama 2026, CogArena |
| 12 | WebSearch | attention sinks / steering / distractor lapses | Sinks & steering in general; nothing on lapse prediction |
| 13 | web-fetch agent | read arXiv 2607.24999 | **FAILED**: arxiv.org not reachable from this sandbox |

## Limitations
- Search engine is US-only, snippet summaries only; claims below come from snippets.
- No backward/forward citation chasing (OpenAlex blocked, arxiv.org blocked).
- No patent search; no bioRxiv/medRxiv/PubMed/Europe PMC search (relevant for the human-ADHD side: ex-Gaussian, SSRT, treatment-response norms).
- Same arXiv ID 2607.24999 surfaced under two titles (CogBattery in one result, CogArena in another). Unresolved: could be a retitled version or a search-summary error. Must verify.
- "No paper found" means "not found by these queries", not "does not exist".
