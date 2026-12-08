# Interactive Data Apps — Streamlit Case Study

**Author:** Arvid Lundervold &nbsp;|&nbsp; **Updated:** 2026-12-08 (2027 edition)  
**Environment:** `bmed365-2027` (`uv`)  
**Audience:** Biomedicine, medicine, and computational science MSc/PhD students

---

## 1. Overview & Seminar Context

This folder provides a hands-on example of turning an open-science dataset into an interactive web application with **Python + Streamlit + Plotly** (adapted from a companion R/Shiny app). It originates from a research seminar by **Prof. Bjørn Sætrevik** (University of Bergen, *HBF meeting, 2025-01-28*) on open, reproducible, multi-lab research:

> **D. C. Vaidis et al. (2024).** *A Multilab Replication of the Induced-Compliance Paradigm of Cognitive Dissonance.*  
> *Advances in Methods and Practices in Psychological Science*, 7(1), 1–26.  
> DOI: [10.1177/25152459231213375](https://doi.org/10.1177/25152459231213375)  
> Open Science Framework (OSF): [https://osf.io/mgjh8/](https://osf.io/mgjh8/)  
> Original R/Shiny pretest explorer: [https://willemsleegers.shinyapps.io/essay-topic-pretest](https://willemsleegers.shinyapps.io/essay-topic-pretest)

The essay-topic pretest dataset covers **4,542 participants** across international labs evaluating **15 essay topics** (`68,130` rows in `prepared-data.csv`).

---

## 2. Third-Party License Notice (**CC BY-NC 4.0**)

> **Important License Distinction:**  
> While original course code in **BMED365-2027** is licensed under the **MIT License**, the Vaidis et al. (2024) replication dataset and published article materials are third-party resources distributed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**. They may be used and adapted for non-commercial educational and research purposes with attribution, and are **not** covered by the repository's MIT license.

To keep the public Git repository lean and license-clean, the two large third-party files are **git-ignored**:

- `code/prepared-data.csv` (~19.4 MB)
- `assets/vaidis-et-al-2024-a-multilab-replication-of-the-induced-compliance-paradigm-of-cognitive-dissonance.pdf` (~2.27 MB)

**How to obtain the full dataset:** Download `prepared-data.csv` from the OSF archive at [https://osf.io/mgjh8/](https://osf.io/mgjh8/) (or retain your existing local copy) and place it inside `Lab5-Comp-Mod/Interactive-data-apps/code/prepared-data.csv`. The small topic lookup table `code/essay-topics.csv` (1.5 KB) is kept in the folder, and `code/explore-data.ipynb` automatically falls back to a synthetic preview if `prepared-data.csv` is absent.

---

## 3. Contents

| Path | Description |
|---|---|
| [`code/app.py`](./code/app.py) | Interactive Streamlit dashboard (filtering by topic, university, gender, age with explicit missing-age toggle; per-university bar chart with Student-$t$ 95% CI / SD error bars) |
| [`code/explore-data.ipynb`](./code/explore-data.ipynb) | Exploratory Jupyter notebook (gracefully falls back to a synthetic preview when `prepared-data.csv` is not present locally) |
| [`code/essay-topics.csv`](./code/essay-topics.csv) | Metadata table listing the 15 essay-topic statements |
| `code/shiny-app.R`, `code/combine-datasets.R`, `code/lab-descriptives.R` | Reference R / Shiny scripts from the original study workflow |

---

## 4. How to Run Locally

From the **repository root** (`BMED365-2027/`), run:

```bash
uv run streamlit run Lab5-Comp-Mod/Interactive-data-apps/code/app.py
```

Your browser will open automatically (typically at `http://localhost:8501`). Press `Ctrl+C` in the terminal to stop the server.

> **Google Colab Note:** **Streamlit requires a persistent local HTTP server (or an external tunnel)** and does **not** run natively inside bare Google Colab notebook cells. Run `app.py` on your own laptop, or run `code/explore-data.ipynb` for static exploration.

---

## 5. Adapting This Pattern for Biomedicine Projects

The same interactive-app design lets you turn your own **BMED365 Lab 5 computational models** — such as the ODE/PDE notebooks [`../notebooks/01-action-potentials.ipynb`](../notebooks/01-action-potentials.ipynb) through [`../notebooks/08-cybernetics-of-wound-healing.ipynb`](../notebooks/08-cybernetics-of-wound-healing.ipynb) — into shareable dashboards where collaborators can explore physiological parameters (ion conductances, tumor growth rates, GFR, drug half-life, MRI TR/TE) without editing Python code:

| Framework | Strengths for Biomedicine MSc/PhD Projects | Colab Friendly? |
|---|---|---|
| [**Streamlit**](https://streamlit.io/) | Fast script-to-dashboard prototyping with sidebar sliders, tables, and Plotly/Matplotlib figures (shown in `code/app.py`) | Local / server (needs tunnel on Colab) |
| [**Gradio**](https://www.gradio.app/) | Quick interactive UIs for ML models, bioimage segmentation, and ODE simulators (`demo.launch(share=True)`) | Yes |
| [**marimo**](https://marimo.io/) | Reactive Python notebooks (no stale hidden cell state!) stored as clean `.py` files that run directly as web apps | Local / WASM export |

---

*Updated 2026-12-08 (2027 edition) | BMED365-2027 Lab 5*
