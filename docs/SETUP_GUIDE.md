# Setup guide (plain English)

## How the repo and the notebook connect
- The code lives in this GitHub repo (branch `claude/zealous-edison-raclxz`). The notebook on Kaggle/Colab **downloads (clones) a copy** of it onto the rented machine, runs it, and produces result files.
- That machine is temporary and has no write access to your repo. **You** carry the results back: download `pilot_results.zip`, then on GitHub use **Add file → Upload files** into `results/raw/` (or send it to me in chat). I analyse it and commit the analysis.
- If the repo is private, the clone fails. Either make it public (fine, it contains no secrets), or create a read-only GitHub token and store it in the platform Secrets (never in the notebook text).

## What the Hugging Face token is
- Hugging Face (HF) hosts the model files. A **token** is a password-like string proving who you are.
- Many models (Qwen, many others) download with no token. **Gated** models (e.g. Llama, Gemma) need: (1) an HF account, (2) clicking "accept licence" on the model's page, (3) a token so the download knows you accepted.
- Create it at huggingface.co → Settings → Access Tokens → **"Read"** type (read-only; can't change anything).
- Put it in **Kaggle Secrets** or **Colab Secrets** under the name `HF_TOKEN`. The notebook reads it from there. **Never paste it in chat, in a cell, or in the repo.** If it leaks, delete it on HF and make a new one.
- It does not make anything faster or pay for anything by itself; it only unlocks gated downloads and avoids download rate limits.

## Free tier (pilot)
- **Use Colab with Google Drive** for crash-safety (the notebook saves every answer to Drive; Kaggle only keeps files after "Save Version"). Kaggle or Colab (free GPU, shorter sessions). Quotas and GPU types change, so check the current limits. Small models (0.5–7B, 4-bit for the biggest) fit. The notebook is resumable if a session ends.

## Credits for the main run (later): what kinds exist
| Credit type | Buys | Needed for | Priority |
|---|---|---|---|
| **GPU rental** (RunPod, Lambda, Vast.ai, Modal, Colab Pro units, or a university cluster) | A GPU by the hour for 7B–30B+ models | Main many-model run, stop-signal (T2), internals (T12) | **Highest** |
| **Hosted open-model API** (Hugging Face Inference Providers, Together, OpenRouter, ...) | Pay per call, no GPU to manage | Cheap behavioural tests on many open models (T1, T4, T5 ...) | Medium |
| **Closed-model API** (Anthropic, OpenAI, Google) | Pay per call | The 2–3 replication models | Lower, small amount |
Keys go in environment variables / platform Secrets (`HF_TOKEN`, `API_KEY` + `API_BASE_URL`, `ANTHROPIC_API_KEY`). I never need to see them. The code reads them from the environment and never writes them anywhere.
Cost control: the runner is resumable, has a trial counter, and I'll add a hard `--max-trials` cap before any paid run.
