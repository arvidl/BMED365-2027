# Lab 5: Computational Modeling in Biomedicine

*BMED365 — Computational Imaging, Modeling and AI in Biomedicine (Spring 2027, UiB & MMIV)*  
*Last updated: 2026-12-08 (2027 edition)*

Block 2 culminates in **mechanistic computational modeling** — shifting from purely empirical data-driven learners ($y \approx f(\mathbf{X}; \theta)$, Labs 0–4) to **first-principles dynamical systems** ($\frac{d\mathbf{y}}{dt} = g(\mathbf{y}, t; \theta)$ and reaction–diffusion PDEs $\partial_t u = D\nabla^2 u + R(u)$), while exploring how **Scientific Machine Learning (SciML)** and **local open-weight LLMs** unite equations with modern AI. Across **19 notebooks**, an interactive **Streamlit / R Shiny** companion app, and **88 classic numerical scripts**, Lab 5 spans excitable membranes, oncology, hemodynamics, muscle mechanics, gene networks, renal filtration, real 4D DCE-MRI tracer kinetics, wound-healing cybernetics, the **`Lab 4 ↔ Lab 5` 7T MRI Kiwi Digital Twin**, and a speculative capstone on consciousness indicators in LLMs.

> **Course-Calendar Tip (Weeks 7–9):**
> - **Modeling Motivation & Demo:** `Mon 15.02.2027, 08:15–10:00` (`9a110bp`) — [intro Google Slides](https://docs.google.com/presentation/d/e/2PACX-1vQ379CEck_b_rA7prSAi3S7vsRTpgCFymsTSUyO8ZwyCgjniQzSbBiyuM6OmABiIWkl5Aa4-FaQmkP2/pub?start=false&loop=false&delayms=3000).
> - **Lab 5 Live Session:** `Fri 19.02.2027, 08:15–10:00` (`9a110bp`).
> - **Summary & *"AI vs. HI"* Reflection:** `Fri 26.02.2027, 08:15–10:00` — directly connects to Notebook `09`!
> - **Home Exam (Inspera):** `Fri 05.03.2027, 09:00–11:00` (see [`Exam/README.md`](../Exam/README.md)).
> - **AI Collaboration Policy (*Centaur / Cyborg vs. Conjurer*):** Use AI assistants (`chat.uib.no`, Google Antigravity, local Ollama/MLX models) to derive equations, prototype solvers, and write tests — **always verify physical units, boundary conditions, solver stability (CFL / stiffness), intermediate plots, and bibliographic DOIs/PMIDs**, and record **AI Provenance**.

---

## Slides

Lab 5 covers **15 of 154 course syllabus codes (9.7%)** (`Z01–Z15`), unified by a 12-frame walkthrough Beamer deck (completing 100% Beamer walkthrough parity across `Quick Start` and `Labs 0–5`):

| Slide Deck | Format | Scope |
|:---|:---|:---|
| **[`Beamer/main.pdf`](./Beamer/main.pdf)** ([`main.tex`](./Beamer/main.tex)) | Beamer PDF (12 frames, 16:9) | **Lab 5 live walkthrough** — empirical vs. mechanistic vs. SciML map, all 19 notebooks, VRAM guide & 105-min session plan |
| **[`Z-ComputationalModeling/main.pdf`](../Course-description-topics/Beamer/Z-ComputationalModeling/main.pdf)** | Topic Beamer PDF (`Z01–Z15`) | Core syllabus concepts: ODEs, Hodgkin–Huxley, tumor/VEGF, hemodynamics, muscle, GRNs, DCE-MRI, wound PDEs & Kiwi Digital Twin |
| **[Lab 5: Computational Modeling (S11)](https://docs.google.com/presentation/d/e/2PACX-1vTN-ccwXAH4e4zPwH_XW7mBC2bjy08wtwo9zvn6wQnxBUjy5Cbls1YyunhjgprbvNvU8cGR8YDRqyxz/pub?start=false&loop=false&delayms=3000)** | Google Slides | Course lecture slides (clickable cover below) |
| **[Modeling Intro & Demo (15 Feb 2027)](https://docs.google.com/presentation/d/e/2PACX-1vQ379CEck_b_rA7prSAi3S7vsRTpgCFymsTSUyO8ZwyCgjniQzSbBiyuM6OmABiIWkl5Aa4-FaQmkP2/pub?start=false&loop=false&delayms=3000)** | Google Slides | Week 7 Monday motivation & live demonstration deck |

[![Lab 5: Computational modeling (BMED365-2027)](./assets/Lab5-slide-0-NotebookLM_2027.png)](https://docs.google.com/presentation/d/e/2PACX-1vTN-ccwXAH4e4zPwH_XW7mBC2bjy08wtwo9zvn6wQnxBUjy5Cbls1YyunhjgprbvNvU8cGR8YDRqyxz/pub?start=false&loop=false&delayms=3000)

*(Optional companion NotebookLM `.pptx` decks in `PPTXs/` and offline static exports in `PDFs/` are kept local / `.gitignore`d to avoid bloating git clones; see [Repository Hygiene & Licenses](#repository-hygiene-ignored-local-assets--licenses).)*

---

## Learning Objectives

After completing the Core and Recommended Lab 5 notebooks, you will be able to:

| Objective | Key Notebooks |
|:---|:---|
| Distinguish **empirical** ($y \approx f(\mathbf{X}; \theta)$), **mechanistic** ($\dot{\mathbf{y}} = g(\mathbf{y}, t; \theta)$), and **hybrid SciML** (Neural ODE / PINN) models, checking physical units, edge regimes, and solver stability (CFL, stiffness) | `01–08`, `Kiwi 00–02` |
| Formulate, integrate, and interpret canonical biomedical ODEs: Hodgkin–Huxley action potentials (6.3 °C & $Q_{10}$), logistic/Gompertz tumor growth & angiogenesis, Windkessel hemodynamics, Hill muscle dynamics, and gene-network motifs | `01–05` |
| Apply **renal Starling forces**, CKD-EPI 2021 eGFR, and a **4-parameter 2-compartment filtration model (2CFM)** with blood-to-plasma correction ($1 - \mathrm{Hct}$) to real 4D DCE-MRI data to estimate single-kidney GFR (`skGFR`) | `06–07` |
| Analyze **bistable feedback control** and spatial **reaction–diffusion PDEs** (stiff `BDF` Fisher–KPP wound healing; Turing morphogenesis across $2x/4x/6x$ ploidy) and quantify **inverse-problem ill-posedness** (SVD, Tikhonov L-curve) | `08`, `Kiwi 01–02` |
| Use **local open-weight LLMs** (Ollama / Apple Silicon `MLX`) safely within hardware VRAM budgets as a computational co-modeler, and critically evaluate speculative AI consciousness criteria ahead of *"AI vs. HI"* | `00-test-llm`, `MLX-Bio-Qwen`, `09` |

---

## Complete Tiered Roadmap (All 19 Notebooks + Apps & Scripts)

> **You do *not* need to complete all 19 notebooks!** All filenames remain unchanged (`90` `.ipynb` files repo-wide). Unless noted otherwise, notebooks run in the main **`bmed365-2027`** `uv` environment (`Python 3.12`, see root [README.md](../README.md#running-jupyter-notebooks)) or in **Google Colab**. Interactive `ipywidgets` panels are guarded behind `RUN_INTERACTIVE_WIDGETS = False` so static snapshots render cleanly on GitHub and `nbviewer` — flip to `True` interactively for live sliders!

### 1. Core Biophysics, Real 4D DCE-MRI & Kiwi Bridge (7 notebooks — CPU / Colab, `~4–5 h`)

| Tier | Notebook | Topic & Key Skills | Launch |
|:---|:---|:---|:---:|
| **Core** | [`01-action-potentials.ipynb`](./notebooks/01-action-potentials.ipynb) | Hodgkin–Huxley (1952) 4D ODE at 6.3 °C, $Q_{10}$, gating ($m,h,n$), absolute/relative refractory periods, phase plane, clinical channelopathies (`Z04`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/01-action-potentials.ipynb) |
| **Core** | [`02-tumor-growth.ipynb`](./notebooks/02-tumor-growth.ipynb) | Exponential, logistic (Verhulst), & Gompertz ODEs, VEGF angiogenesis, 2D spatial PDE with **CFL stability**, glioblastoma bridge (`Z05–Z06`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/02-tumor-growth.ipynb) |
| **Core** | [`06-kidney-filtration.ipynb`](./notebooks/06-kidney-filtration.ipynb) | Clamped Starling filtration ($\mathrm{GFR} \ge 0$), afferent/efferent resistance, tubular glucose $T_m$, CKD-EPI 2021 race-free eGFR (`Z11`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/06-kidney-filtration.ipynb) |
| **Core** | [`07-dce-mri-kidney-explore.ipynb`](./notebooks/07-dce-mri-kidney-explore.ipynb) | **Real 2005 4D DCE-MRI** (oblique coronal, $\Delta t = 2.508$\,s), aortic AIF with $1-\mathrm{Hct}$ plasma scaling, 4-param 2CFM ODE fit for `skGFR` (`Z11, Z13`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/07-dce-mri-kidney-explore.ipynb) |
| **Core (Bridge)** | [`Kiwi 00: Math Primer`](./Kiwi-challenge/notebooks/00-kiwi-math-primer-for-biomedicine.ipynb) | Visual "Rosetta Stone" ($\sum, \int, \frac{dy}{dt}, \nabla^2 c, \arg\min, \mathrm{Re}\,\lambda$) → plain clinical English, 1-line `NumPy`, & 6 visual toys (`Z01–Z03`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/Kiwi-challenge/notebooks/00-kiwi-math-primer-for-biomedicine.ipynb) |
| **Core (Bridge)** | [`Kiwi 00a: Multi-Scale Atlas`](./Kiwi-challenge/notebooks/00a-kiwi-anatomical-and-physiological-atlas.ipynb) | Shared `Lab 4 ↔ Lab 5` atlas: open-access photography, histology (`PMC3797463`, `PMC3261216`), 7T $T_2$-MRI contrast inversion & GI parallels | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/Kiwi-challenge/notebooks/00a-kiwi-anatomical-and-physiological-atlas.ipynb) |
| **Core (Bridge)** | [`Kiwi 01: Growth & Morphogenesis`](./Kiwi-challenge/notebooks/01-kiwi-growth-and-morphogenesis.ipynb) | Seed-hormone saturation, *Shy Girl* (`SyGl`) XY toggle switch, Hall's 160-day turgor/starch/sugar ODEs, Bloch $T_2$, 1D ring Turing (`K=33`), 2D diffusion (`Z14`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/Kiwi-challenge/notebooks/01-kiwi-growth-and-morphogenesis.ipynb) |

### 2. Recommended Physiological Systems & Wound Cybernetics (4 notebooks — CPU / Colab, `~2.5–3 h`)

| Tier | Notebook | Topic & Key Skills | Launch |
|:---|:---|:---|:---:|
| **Recommended** | [`03-cardiovascular-flow.ipynb`](./notebooks/03-cardiovascular-flow.ipynb) | 2- & 3-element Windkessel ODEs, valve-gated ejection ($Q_0$), synthetic ECG/BP waveforms, arterial compliance; conceptual Poiseuille & baroreflex (`Z07–Z08`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/03-cardiovascular-flow.ipynb) |
| **Recommended** | [`04-muscle-force.ipynb`](./notebooks/04-muscle-force.ipynb) | Hill force–velocity hyperbola, force–length overlap, cross-bridge cycling, overdamped twitch mechanics, CPG motor oscillators (`Z09`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/04-muscle-force.ipynb) |
| **Recommended** | [`05-cell-signaling.ipynb`](./notebooks/05-cell-signaling.ipynb) | Ligand–receptor kinetics, central dogma SVGs, Milo et al. (2002) motifs, bistable toggle switch, repressilator, spatial PDE, conceptual MAPK cascades (`Z10`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/05-cell-signaling.ipynb) |
| **Recommended** | [`08-cybernetics-of-wound-healing.ipynb`](./notebooks/08-cybernetics-of-wound-healing.ipynb) | 4-phase wound cybernetics, bounded bistable chronic-wound ODE + day-25 rescue pulse, stiff `BDF` Fisher–KPP PDE with GF & ECM coupling (`Z12`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/08-cybernetics-of-wound-healing.ipynb) |

### 3. Advanced Digital Twin & Speculative Capstone (2 notebooks — CPU / Colab)

| Tier | Notebook | Topic & Key Skills | Launch |
|:---|:---|:---|:---:|
| **Advanced** | [`Kiwi 02: Digital Twin & Inverse`](./Kiwi-challenge/notebooks/02-kiwi-digital-twin-and-inverse-problems.ipynb) | Polyploid ($2x/4x/6x$) Turing dispersion (`35 → 45 → 53` modes), 3D SSI seed repulsion (`R = 1.123`, `p = 0.0075`), SVD & Tikhonov L-curve, synthetic 3D Bloch-MRI + Rician noise (`Z15`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/Kiwi-challenge/notebooks/02-kiwi-digital-twin-and-inverse-problems.ipynb) |
| **Speculative** | [`09-computational-consciousness-in-LLMs.ipynb`](./notebooks/09-computational-consciousness-in-LLMs.ipynb) | **15 consciousness indicators** (14 Butlin et al. 2025 + Gray's Comparator ODE), `nilearn` **21-ROI** MNI glass brain, SAEs, Oct 2025–Feb 2026 findings — seeds `26 Feb` *"AI vs. HI"* | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/notebooks/09-computational-consciousness-in-LLMs.ipynb) |

> **Companion Printable Guides (`Kiwi-challenge/docs/`):**
> - **[Part 1: Foundations, Atlas & Morphogenesis](./Kiwi-challenge/docs/foundations-atlas-and-morphogenesis.md)** ([PDF](./Kiwi-challenge/docs/foundations-atlas-and-morphogenesis.pdf)) — covers `Kiwi 00`, `00a`, `01`.
> - **[Part 2: Inverse Problems & Digital Twin](./Kiwi-challenge/docs/inverse-problems-and-digital-twin.md)** ([PDF](./Kiwi-challenge/docs/inverse-problems-and-digital-twin.pdf)) — covers `Kiwi 02`.
> - See also [`Kiwi-challenge/README.md`](./Kiwi-challenge/README.md) ([PDF](./Kiwi-challenge/Lab5-Kiwi-challenge-README.pdf)).

### 4. Optional Local Open-Weight LLMs & Apple Silicon MLX (4 notebooks)

| Tier | Notebook | Backend / Environment | Launch |
|:---|:---|:---|:---:|
| **Optional LLM** | [`00-test-llm.ipynb`](./00-test-llm.ipynb) | Local **Ollama** (`http://localhost:11434/v1` OpenAI-compat API, offline-safe `RUN_LIVE_OLLAMA = False`, Windows-safe `model_tag` output naming) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/00-test-llm.ipynb) |
| **Optional MLX** | [`MLX-Bio-Qwen/01-compmod-intro.ipynb`](./MLX-Bio-Qwen/notebooks/01-compmod-intro.ipynb) | FitzHugh–Nagumo, Hodgkin–Huxley, Ornstein–Uhlenbeck noise & Bloch MRI — separate `mlx-bio` env (Apple Silicon) or Colab `google.colab.ai` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/MLX-Bio-Qwen/notebooks/01-compmod-intro.ipynb) |
| **Optional MLX** | [`MLX-Bio-Qwen/02-compmod-Q-and-A.ipynb`](./MLX-Bio-Qwen/notebooks/02-compmod-Q-and-A.ipynb) | Multi-persona computational modeling Q&A GUI (`ipywidgets`, LaTeX post-processing, unified-memory guard, Colab Gemini fallback) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/MLX-Bio-Qwen/notebooks/02-compmod-Q-and-A.ipynb) |
| **Optional MLX** | [`MLX-Bio-Qwen/03-compmod-fine-tuning.ipynb`](./MLX-Bio-Qwen/notebooks/03-compmod-fine-tuning.ipynb) | Local LoRA / QLoRA adaptation on Apple Silicon (`python -m mlx_lm lora --num-layers`, `make_sampler`) — see [`MLX-Bio-Qwen/README.md`](./MLX-Bio-Qwen/README.md) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/MLX-Bio-Qwen/notebooks/03-compmod-fine-tuning.ipynb) |

### 5. Interactive Data Apps & Classic Numerical Programming Extra (2 notebooks + apps & scripts)

| Folder | Contents | Notes & License | Launch |
|:---|:---|:---|:---:|
| **[`Interactive-data-apps/`](./Interactive-data-apps/README.md)** | [`code/explore-data.ipynb`](./Interactive-data-apps/code/explore-data.ipynb), [`code/app.py`](./Interactive-data-apps/code/app.py) (`Streamlit` 1.60 `width="stretch"`), & R `shiny-app.R` | Multi-lab cognitive dissonance replication (Vaidis et al. 2024; `19.4 MB` CSV downloadable from `osf.io/mgjh8`; paper is **CC BY-NC 4.0**) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/Interactive-data-apps/code/explore-data.ipynb) |
| **[`prog4comp-SL-HPL-extra/`](./prog4comp-SL-HPL-extra/README.md)** | [`notebooks/Taylor_exp.ipynb`](./prog4comp-SL-HPL-extra/notebooks/Taylor_exp.ipynb) + **88 Python-3-patched `.py` scripts** (`src/`) | Archive from Linge & Langtangen, *Programming for Computations — Python* (**GPL v3.0**; see folder `LICENSE`) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/prog4comp-SL-HPL-extra/notebooks/Taylor_exp.ipynb) |

*If GitHub's native notebook viewer times out on a large notebook, prepend `https://nbviewer.jupyter.org/github/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/...` or click the Colab badge.*

---

## 2026/2027 Technology Outlook: SciML, Reactive Notebooks & Local LLM Sizing

### Scientific Machine Learning (SciML) & Interactive Publishing

| Technology | What It Adds Beyond Classical `SciPy` / Jupyter | Ecosystem Examples |
|:---|:---|:---|
| **Neural ODEs** | Learn unknown continuous dynamics $\dot{\mathbf{y}} = f_\theta(\mathbf{y}, t)$ from irregularly sampled longitudinal data | `JAX + Diffrax`, `torchdiffeq` |
| **PINNs** | Embed PDE residuals and boundary/initial conditions directly inside the neural training loss | `DeepXDE`, `NVIDIA PhysicsNeMo` |
| **Neural Operators** | Learn resolution-invariant PDE solution operators for fast surrogate simulation | `FNO`, `DeepONet` |
| **Reactive Notebooks** | Eliminate hidden out-of-order cell state with pure-Python files that double as shareable web apps | **`marimo`**, alongside `Streamlit` & `Gradio` |

### Local Open-Weight LLM Sizing (Late 2026, 4-bit Quantization)

| Unified RAM / VRAM | Suggested Open-Weight Models | Approx. Footprint | Notes |
|:---|:---|:---:|:---|
| **8–16 GB** | `Qwen 3 4B / 8B`, `Gemma 3 4B`, `MedGemma 4B` | `~2.5–5.5 GB` | Safe laptop default; avoids swapping/OOM |
| **24–36 GB** | `Qwen 3 14B / 30B-A3B`, `Gemma 3 12B`, `MedGemma 27B` *(tight on 24 GB)* | `~8–18 GB` | Strong equation derivation & code generation |
| **64–128 GB+** | `Qwen 3 32B / 72B`, `DeepSeek-R1-0528` distills | `~20–45 GB` | Full local co-modeler & LoRA/QLoRA fine-tuning |
| **Cloud / Free** | [`chat.uib.no`](https://chat.uib.no) or Colab `google.colab.ai` | `0 GB local` | Zero local setup required for all students |

---

## Suggested Live Session Schedule (Fri 19.02.2027, 08:15–10:00 — 105 min)

| Time | Duration | Activity |
|:---|:---:|:---|
| `08:15–08:30` | 15 min | Walkthrough slides ([`Beamer/main.pdf`](./Beamer/main.pdf)): empirical vs. mechanistic vs. SciML & navigating the 19 notebooks |
| `08:30–08:50` | 20 min | Live ODE/PDE demos: [`01-action-potentials`](./notebooks/01-action-potentials.ipynb) (HH refractory period) & [`02-tumor-growth`](./notebooks/02-tumor-growth.ipynb) (CFL stability) |
| `08:50–09:05` | 15 min | *Break + local `uv` / Colab troubleshooting* |
| `09:05–09:25` | 20 min | Real-data inverse fitting: [`07-dce-mri-kidney-explore`](./notebooks/07-dce-mri-kidney-explore.ipynb) (4D Capio MRI, AIF $1-\mathrm{Hct}$, `skGFR`) |
| `09:25–09:45` | 20 min | `Lab 4 ↔ Lab 5` loop: [`Kiwi 01–02`](./Kiwi-challenge/README.md) (Turing morphogenesis, Tikhonov L-curve, synthetic Bloch-MRI) |
| `09:45–10:00` | 15 min | Local LLMs (`Ollama`/`MLX`), [`08` wound rescue](./notebooks/08-cybernetics-of-wound-healing.ipynb), [`09` consciousness preview](./notebooks/09-computational-consciousness-in-LLMs.ipynb) → *"AI vs. HI"* |

---

## How Lab 5 Connects to the Rest of BMED365

- **← [Quick Start](../Lab-QuickStart/README.md) & [Lab 0 (ML)](../Lab0-ML/README.md):** Contrasts statistical regression ($y \approx f(\mathbf{X}; \theta)$) with physics-based ODE/PDE parameter estimation.
- **← [Lab 1 (Network Science)](../Lab1-NetworkSci-PSN/README.md):** Extends static biological graphs to dynamical gene-regulatory motifs (`05`) and 21-ROI brain comparator circuits (`09`).
- **← [Lab 2 (Deep Learning)](../Lab2-DL/README.md):** Links synthetic ECG waveforms (`03`) to MIT-BIH arrhythmia classification (`Part B4`), and neural networks to Neural ODEs / PINNs.
- **← [Lab 3 (GenAI & LLMs)](../Lab3-GenAI-LLM/README.md):** Extends cloud LLM prompting & neurosymbolic reasoning to **private, local open-weight LLMs** (`00-test-llm`, `MLX-Bio-Qwen`) and interpretability/consciousness criteria (`09`).
- **↔ [Lab 4 (Computational Imaging)](../Lab4-Comp-Imag/README.md):** Reuses the exact same 7T kiwifruit MRI (zero duplication) to turn image analysis into a **generative Bloch-MRI Digital Twin** (`Kiwi 00–02`), and bridges BraTS glioma volumetry to tumor growth ODEs/PDEs (`02`).
- **→ Week 8 *"AI vs. HI"* (`26 Feb`) & [Home Exam](../Exam/README.md) (`05 Mar`):** Synthesizes quantitative modeling, validation, and human-vs-AI reasoning across `Z01–Z15`.

---

## Repository Hygiene, Ignored Local Assets & Licenses

To keep `git clone` fast and **100% Windows-compatible** (NTFS forbids `:` in filenames), the following heavy, regenerable, or non-MIT items are listed in root [`.gitignore`](../.gitignore) and untracked from git (while remaining intact if present locally):

- `llm_results/` — sample Ollama outputs whose legacy `model:tag` filenames contained `:`; `00-test-llm.ipynb` now writes Windows-safe `model_tag` filenames.
- `PPTXs/` (`~81 MB`), `PDFs/` (`~22 MB`), `notebooks/gifs/` (`~14 MB`), `notebooks/09-computational-consciousness-in-LLMs.slides.{html,pdf}`, and `notebooks/plan-09-consciousness-notebook.md` — regenerable presentation exports and unused animations.
- `notebooks/data/` — 4D DCE-MRI NIfTI scan downloaded on demand at runtime by `07-dce-mri-kidney-explore.ipynb`.
- `Interactive-data-apps/code/prepared-data.csv` (`19.4 MB`, download from [`osf.io/mgjh8`](https://osf.io/mgjh8/)) and the Vaidis et al. (2024) replication PDF (**CC BY-NC 4.0**, outside this repository's MIT license — see [`Interactive-data-apps/README.md`](./Interactive-data-apps/README.md)).
- `prog4comp-SL-HPL-extra/` is governed by **GNU GPL v3.0** (see [`prog4comp-SL-HPL-extra/LICENSE`](./prog4comp-SL-HPL-extra/LICENSE)).

---

## Your Turn!

Every notebook includes **`Your Turn!`** reflection prompts and parameter experiments. Compare at least one **Core ODE/PDE notebook** (`01`, `02`, or `06–07`) with one **Bridge / Systems notebook** (`Kiwi 01–02` or `08`), try breaking a numerical solver deliberately (e.g. violating CFL in `02`), and note one parameter you could *not* uniquely identify from noisy data alone!
