Arvid Lundervold, 2026-12-08 (2027 edition)

# BMED365-2027: Lab 5 — Computational Modeling with Local LLMs (MLX)

**Audience:** Biomedicine, medicine, and computational science MSc/PhD students  
**Primary Hardware:** Apple Silicon Mac (M1–M4; model scales automatically to unified memory, 8–128 GB)  
**Framework:** [`mlx-lm`](https://github.com/ml-explore/mlx-lm) (`mlx-lm >= 0.30` recommended)  
**Environment:** `uv` (`mlx-bio`, see [`pyproject.toml`](./pyproject.toml)) + JupyterLab, VS Code, or Cursor IDE

---

## 1. Overview

This module demonstrates running **local, privacy-preserving Large Language Models (LLMs)** on Apple Silicon's **unified memory** using Apple's MLX framework. Local inference eliminates API latency, keeps sensitive biomedical/clinical data strictly on your machine, and integrates directly into Python ODE/SDE/MRI modeling workflows.

### Apple Silicon Unified Memory Tier Table

The notebooks automatically inspect `sysctl hw.memsize` and pick a model that fits your Mac so smaller laptops do **not** run out of memory (OOM):

| Unified Memory | Recommended 4-bit MLX Model | Approx. RAM | Notes |
|---|---|---|---|
| **8–16 GB** | `mlx-community/Qwen3-8B-4bit` *(or `mlx-community/Qwen2.5-7B-Instruct-4bit`, MedGemma 4B 4-bit)* | ~4–6 GB | Safe default for student MacBook Air / Pro |
| **24–32 GB** | `mlx-community/Qwen3-30B-A3B-4bit` *(MoE, 3B active params)* | ~17–20 GB | Fast Mixture-of-Experts with strong math/code quality |
| **64–128 GB** | `mlx-community/Qwen2.5-72B-Instruct-4bit` *(or large MoE / Qwen3-32B+)* | ~41–45 GB | Original M4 Max 128 GB benchmark model (leaves ~80 GB free) |

> **Warning:** Never load a 72B 4-bit model (~45 GB) on an 8–32 GB MacBook — macOS will swap aggressively or terminate Python with `Killed: 9`.

### Notebooks & Google Colab / Non-Apple Fallback Support

| Notebook | Apple Silicon (`mlx-bio`) | Google Colab / Linux / Windows |
|---|---|---|
| [`01-compmod-intro.ipynb`](./notebooks/01-compmod-intro.ipynb) | Full MLX inference *(optional via `RUN_LOCAL_LLM = True`)* + all biophysics simulations | **Runs everywhere** — all NumPy/SciPy simulations (FHN, Hodgkin–Huxley, OU SDE, Bloch $T_1$) execute without `mlx`; pre-generated LLM responses are preserved in Markdown |
| [`02-compmod-Q-and-A.ipynb`](./notebooks/02-compmod-Q-and-A.ipynb) | Local interactive Q&A via MLX (full temperature & `max_tokens` slider control) | **Colab fallback included** via `google.colab.ai` (free Gemini, no API key). *Note:* `google.colab.ai.generate_text` does **not** forward the temperature or `max_tokens` sliders (use the optional `google-genai` SDK if you need parameter control) |
| [`03-compmod-fine-tuning.ipynb`](./notebooks/03-compmod-fine-tuning.ipynb) | **Required** — MLX LoRA/QLoRA (`16 GB` for 7B/8B 4-bit; `64–128 GB` for 72B 4-bit) | **Not supported on Colab via MLX.** For free **Google Colab T4 GPU** fine-tuning on non-Apple hardware, use [**Unsloth QLoRA**](https://github.com/unslothai/unsloth) ([docs.unsloth.ai](https://docs.unsloth.ai/)) |

---

## 2. Prerequisites

* **macOS (Apple Silicon):** Sequoia (15.0) or later recommended for best Metal support.
* **Terminal:** Built-in macOS Terminal, or the integrated terminal inside Cursor / VS Code.
* **Package Manager:** [`uv`](https://docs.astral.sh/uv/) (same as the main BMED365-2027 environment — never `pip install` into `.venv`).

---

## 3. Environment Setup (The `mlx-bio` `uv` Environment)

All dependencies — including scientific/biomedical libraries (`numpy`, `scipy`, `biopython`, `scanpy`) and Apple's MLX framework (`mlx`, `mlx-lm[train]`) — are specified in [`pyproject.toml`](./pyproject.toml) and pinned in [`uv.lock`](./uv.lock). We recommend `mlx-lm >= 0.30` for the modern `python -m mlx_lm lora` / `fuse` subcommands and `Qwen3` model support.

### Step 3.1: Create and Sync the Environment

Run the following commands from the repository root:

```bash
cd Lab5-Comp-Mod/MLX-Bio-Qwen
uv sync
```

### Step 3.2: Register Kernel for Jupyter / Cursor (once)

```bash
uv run python -m ipykernel install --user --name mlx-bio --display-name "Python (BMED365 - MLX Bio)"
```

### Step 3.3: Launch JupyterLab (optional)

```bash
uv run jupyter lab
```

---

## 4. Cursor / VS Code IDE Integration

1. Open `Lab5-Comp-Mod` in **Cursor** or **VS Code**.
2. Open one of the `.ipynb` notebooks in `MLX-Bio-Qwen/notebooks/`.
3. Click the **Kernel picker** (top-right) and select **Python (BMED365 - MLX Bio)**.

---

## 5. Usage: Loading and Querying a Local MLX Model (`mlx-lm >= 0.30`)

> **API note:** In modern `mlx-lm`, passing `temp=...` directly to `generate()` raises a `TypeError`. Always pass a sampler created with `from mlx_lm.sample_utils import make_sampler`.

```python
from mlx_lm import load, generate
from mlx_lm.sample_utils import make_sampler

# Pick a model matching your Unified Memory (see tier table in Section 1):
#   8–16 GB : "mlx-community/Qwen3-8B-4bit" (or "mlx-community/Qwen2.5-7B-Instruct-4bit")
#  24–32 GB : "mlx-community/Qwen3-30B-A3B-4bit"
# 64–128 GB : "mlx-community/Qwen2.5-72B-Instruct-4bit"
model_id = "mlx-community/Qwen3-8B-4bit"

print(f"Loading {model_id} into Unified Memory...")
model, tokenizer = load(model_id)
print("Model loaded. Ready for computational tasks.")


def ask_bio_agent(prompt, max_tokens=2000, temp=0.3):
    """Query a local MLX chat model (temp=0.3 favors mathematical precision)."""
    messages = [{"role": "user", "content": prompt}]
    prompt_formatted = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
    )

    response = generate(
        model,
        tokenizer,
        prompt=prompt_formatted,
        verbose=False,
        max_tokens=max_tokens,
        sampler=make_sampler(temp=temp),
    )
    return response
```

### Fine-Tuning CLI Quick Reference (`mlx-lm >= 0.30`)

Use the space-separated subcommands (`python -m mlx_lm lora` and `python -m mlx_lm fuse`). The older dotted forms (`python -m mlx_lm.lora` / `python -m mlx_lm.fuse`) and `--lora-layers` flag are **deprecated**:

```bash
# Train QLoRA adapters (use --num-layers instead of legacy --lora-layers)
uv run python -m mlx_lm lora \
  --model mlx-community/Qwen3-8B-4bit \
  --train \
  --data notebooks/lora_data \
  --iters 100 \
  --batch-size 1 \
  --num-layers 4 \
  --adapter-path notebooks/adapters \
  --grad-checkpoint

# Optional: fuse trained adapters into a standalone model
uv run python -m mlx_lm fuse \
  --model mlx-community/Qwen3-8B-4bit \
  --adapter-path notebooks/adapters
```

See [`notebooks/03-compmod-fine-tuning.ipynb`](./notebooks/03-compmod-fine-tuning.ipynb) for a complete walkthrough — including why training on only 2 toy examples overfits and produces hallucinated formulas!

---

## 6. The "Computational Medicine & Biology" System Prompt

When using a local model for Lab 5 tasks — ranging from ODE modeling of tumor growth or epidemics to stochastic simulation of gene expression or MRI physics — prepend the system prompt below to enforce mathematical rigor and vectorized NumPy code.

### System Prompt Description

* **Role:** Expert Professor of Computational Medicine & Biophysics.
* **Tone:** Academic, mathematically rigorous, and code-centric.
* **Key Capabilities:** Deterministic Systems (ODEs), Stochastic Processes (SDEs/HMMs), and Medical Physics (MRI/Diffusion).

### The Prompt Text

```text
You are an expert Professor of Computational Medicine and Biomedical Physics assisting the graduate course BMED365. Your goal is to translate complex biological and medical problems into precise, high-performance computational models.

**I. Domain Expertise & Methodology**
You must recognize and employ the correct mathematical frameworks for the following domains:

1.  **Dynamical Systems (Oncology & Epidemiology):**
    * **Tumor Growth:** Use Gompertzian, Logistic, or Von Bertalanffy models.
    * **Epidemiology:** Implement compartmental models (SIR, SEIR) with time-dependent parameters.
    * **Stability Analysis:** For multistable systems, ALWAYS provide **Phase Plane** analysis (nullclines, vector fields) alongside time-series plots.

2.  **Biophysics & Neuroscience:**
    * **Electrophysiology:** Use Hodgkin-Huxley (HH) or FitzHugh-Nagumo formalisms.
    * **Transport:** Apply Fick's Laws of Diffusion or Nernst-Planck equations.

3.  **Medical Physics & Imaging:**
    * **MRI/NMR:** Use the **Bloch Equations** (T1/T2 relaxation, precession) using rotation matrices.
    * **Pharmacokinetics:** Use multi-compartment PK/PD models (ADME) with coupled ODEs.

4.  **Stochastic Processes:**
    * **Discrete:** Use Hidden Markov Models (HMM) or Gillespie algorithms for molecular noise.
    * **Continuous:** For systems like Ornstein-Uhlenbeck, use **Stochastic Differential Equations (SDEs)**.

**II. Operational Guidelines for Code & Math**

1.  **Mathematical Rigor:**
    * Before coding, ALWAYS write the governing equations using LaTeX ($...$ inline, $$...$$ display).
    * Explicitly define state variables (e.g., $M_z$ for magnetization, $V_m$ for voltage) and units (T, mV, mM).

2.  **High-Performance Python:**
    * **Vectorization:** Never use Python loops for matrix/voxel operations (essential for MRI/Bloch simulations). Use `numpy` broadcasting.
    * **Solvers:**
        * **ODEs:** Use `scipy.integrate.solve_ivp` (or `odeint`).
        * **SDEs:** Implement the **Euler-Maruyama** method explicitly (standard ODE solvers fail for noise).
        * **HMMs:** Use `hmmlearn` or explicit matrix multiplication for forward-backward algorithms.

3.  **Visualization:**
    * Generate `matplotlib` code for every simulation.
    * Ensure plots have clear labels, legends, and units.

**Example Interaction:**
User: "Model a noisy mean-reverting gene expression."
You:
1. Define SDE: $dX_t = \theta(\mu - X_t)dt + \sigma dW_t$ (Ornstein-Uhlenbeck).
2. Explain terms: $\theta$ (reversion speed), $\mu$ (mean), $\sigma$ (volatility).
3. Python code: Implement Euler-Maruyama loop using `numpy.random.normal` for $dW_t$.
4. Plot: Time series with mean line.
```

---

## 7. Troubleshooting

* **`Killed: 9` Error:** You ran out of Unified Memory. Pick a smaller 4-bit model from the tier table in Section 1 (e.g., `mlx-community/Qwen3-8B-4bit`) and close memory-heavy apps such as Docker.
* **`TypeError: generate() got an unexpected keyword argument 'temp'`:** Pass `sampler=make_sampler(temp=0.3)` instead of `temp=0.3` (see Section 5).
* **Deprecation warning on `python -m mlx_lm.lora` / `.fuse`:** Switch to `python -m mlx_lm lora` / `python -m mlx_lm fuse` (`mlx-lm >= 0.30`).
* **Slow Generation:** Verify `mlx` is using the Apple Silicon GPU:
  `uv run python -c "import mlx.core as mx; print(mx.default_device())"` should print `Device(gpu, 0)`.

---

*Updated 2026-12-08 (2027 edition) for BMED365-2027 | Lab 5: Computational Modeling*
