"""One interface for every model. A backend turns a prompt into text (+ token count, optional logprob).
Secrets (HF token, API keys) are read from environment variables ONLY; never stored in the repo."""
import os, random, re

class Backend:
    name = "base"
    def generate(self, prompt, temperature=0.7, max_tokens=256, seed=None):
        raise NotImplementedError

class MockBackend(Backend):
    """Fake model for dry runs. Solves the pilot arithmetic items with a tunable lapse chance."""
    def __init__(self, lapse_p=0.03, base_err=0.02, seed=0, name="mock"):
        self.name = name; self.lapse_p, self.base_err = lapse_p, base_err
        self.rng = random.Random(seed); self.in_lapse = 0
    def generate(self, prompt, temperature=0.7, max_tokens=256, seed=None):
        m = re.search(r"\[truth=(-?\d+)\]", prompt)          # test-only hook; real models never see this
        truth = int(m.group(1)) if m else 0
        if self.in_lapse == 0 and self.rng.random() < self.lapse_p: self.in_lapse = 3  # lapses come in bursts
        if self.in_lapse: self.in_lapse -= 1; ans = truth + self.rng.randint(1, 50)
        elif self.rng.random() < self.base_err: ans = truth + 1
        else: ans = truth
        return {"text": f"Answer: {ans}", "n_tokens": 4, "logprob": None}

class HFLocalBackend(Backend):
    """Runs a downloaded Hugging Face model on the notebook's GPU. Needs `transformers`, `torch`.
    HF_TOKEN env var is only needed for gated models (e.g. Llama) after you accept their licence."""
    def __init__(self, model_id, dtype="auto", load_in_4bit=False):
        import torch
        from transformers import AutoTokenizer, AutoModelForCausalLM
        tok = os.environ.get("HF_TOKEN") or None
        self.name = model_id
        self.tok = AutoTokenizer.from_pretrained(model_id, token=tok)
        kw = dict(token=tok, device_map="auto")
        if load_in_4bit:
            from transformers import BitsAndBytesConfig
            kw["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True)
        else:
            kw["torch_dtype"] = dtype
        self.model = AutoModelForCausalLM.from_pretrained(model_id, **kw)
        self.torch = torch
    def generate(self, prompt, temperature=0.7, max_tokens=256, seed=None):
        torch = self.torch
        if seed is not None: torch.manual_seed(seed)
        msgs = [{"role": "user", "content": prompt}]
        text = self.tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True) \
            if self.tok.chat_template else prompt
        ids = self.tok(text, return_tensors="pt", add_special_tokens=False).to(self.model.device)
        out = self.model.generate(**ids, max_new_tokens=max_tokens, do_sample=temperature > 0,
                                  temperature=max(temperature, 1e-5), return_dict_in_generate=True, output_scores=True)
        new = out.sequences[0, ids["input_ids"].shape[1]:]
        lps = [torch.log_softmax(s[0], -1)[t].item() for s, t in zip(out.scores, new)]
        return {"text": self.tok.decode(new, skip_special_tokens=True), "n_tokens": len(new),
                "logprob": sum(lps) / max(len(lps), 1)}

class OpenAICompatBackend(Backend):
    """Any OpenAI-style chat endpoint (Hugging Face Inference Providers, OpenRouter, Together, ...).
    Env: API_BASE_URL, API_KEY."""
    def __init__(self, model_id, base_url=None, key_env="API_KEY"):
        from openai import OpenAI
        self.name = model_id
        self.c = OpenAI(base_url=base_url or os.environ["API_BASE_URL"], api_key=os.environ[key_env])
    def generate(self, prompt, temperature=0.7, max_tokens=256, seed=None):
        r = self.c.chat.completions.create(model=self.name, messages=[{"role": "user", "content": prompt}],
                                           temperature=temperature, max_tokens=max_tokens, seed=seed)
        return {"text": r.choices[0].message.content or "", "n_tokens": r.usage.completion_tokens, "logprob": None}

class AnthropicBackend(Backend):
    """Env: ANTHROPIC_API_KEY."""
    def __init__(self, model_id):
        import anthropic
        self.name = model_id; self.c = anthropic.Anthropic()
    def generate(self, prompt, temperature=0.7, max_tokens=256, seed=None):
        r = self.c.messages.create(model=self.name, max_tokens=max_tokens, temperature=temperature,
                                   messages=[{"role": "user", "content": prompt}])
        return {"text": r.content[0].text, "n_tokens": r.usage.output_tokens, "logprob": None}

def make_backend(spec):
    """spec examples: 'mock', 'mock:0.1', 'hf:Qwen/Qwen2.5-1.5B-Instruct', 'api:<model>', 'anthropic:<model>'"""
    kind, _, arg = spec.partition(":")
    if kind == "mock": return MockBackend(lapse_p=float(arg) if arg else 0.03, name=spec)
    if kind == "hf": return HFLocalBackend(arg, load_in_4bit=os.environ.get("CCB_4BIT") == "1")
    if kind == "api": return OpenAICompatBackend(arg)
    if kind == "anthropic": return AnthropicBackend(arg)
    raise ValueError(spec)
