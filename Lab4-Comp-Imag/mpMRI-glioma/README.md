# Lab 4: Brain Imaging (mpMRI) in Glioma

*Last updated: 2026-12-08 (2027 edition)*

This sub-module gives an example-based introduction to **3D multiparametric Magnetic Resonance Imaging (mpMRI)** of brain tumors (gliomas) using Python, PyTorch, [MONAI](https://monai.io), and Bergen's [`fastMONAI`](https://fastmonai.no) toolkit (developed by Satheshkumar Kaliyugarasan and Alexander S. Lundervold at [MMIV](https://mmiv.no/machinelearning)).

> **WHO CNS5 (2021) Clinical Note & Course Bridge:**
> The Medical Segmentation Decathlon dataset **`Task01_BrainTumour`** originates from **BraTS 2016/2017** (pre-WHO CNS5), where legacy histopathologic labels *"glioblastoma" (HGG)* and *"lower-grade glioma" (LGG)* mix molecular lineages. Under **WHO CNS5 (Louis et al., 2021)**, *Glioblastoma* is strictly ***IDH*-wildtype** (CNS WHO grade 4), while former "*IDH*-mutant glioblastoma" is classified as ***Astrocytoma, IDH-mutant, CNS WHO grade 4***. Pair this sub-module directly with **[Lab 3 `08-neurosymbolic-ai.ipynb`](../../Lab3-GenAI-LLM/notebooks/08-neurosymbolic-ai.ipynb)** (WHO CNS5 knowledge graph) and your **[Glioblastoma Team Project](../../Team-project/README.md)**!

> **Label Convention Warning (`MSD Task01` vs. raw `BraTS`):**
> `Task01_BrainTumour/dataset.json` encodes **`0 = background`**, **`1 = edema (SNFH)`**, **`2 = non-enhancing / necrotic tumor core`**, **`3 = enhancing tumor`** — note that labels **`1` and `2` are swapped** relative to raw BraTS 2016–2021 (`1 = NCR/NET, 2 = edema, 4 = ET`). BraTS 2024 post-treatment cohorts also add label `4 = resection cavity (RC)`. Standard clinical evaluation evaluates nested regions: **WT** $= 1 \cup 2 \cup 3$, **TC** $= 2 \cup 3$, **ET** $= 3$.

---

## Slides

[![Lab 4: Brain imaging (mpMRI) in glioma (BMED365-2027)](assets/Lab4_first_slide_2027.png)](https://docs.google.com/presentation/d/e/2PACX-1vRGzmP6zmGLKR7W2l6lEHnG00dgGJglnQZDbZHAx3NaI-Rio9SBXnqW6sEAT_jZloshw0oZ8XtAgYSS/pub?start=false&loop=false&delayms=3000)

*See also the parent [Lab 4 Beamer Walkthrough (`../Beamer/main.pdf`)](../Beamer/main.pdf) and topic deck [B-ImageAnalysis (`B01–B06`)](../../Course-description-topics/Beamer/B-ImageAnalysis/main.pdf).*

---

## Notebooks

| Tier | Notebook | Description & Environment | 1-Click Launch |
|:---|:---|:---|:---:|
| **Recommended** | **[`01_medical_imaging.ipynb`](./01_medical_imaging.ipynb)** | End-to-end **3D PyTorch U-Net** on MSD `Task01_BrainTumour` (FLAIR, $T_1$, $T_1$-Gd, $T_2$), compact pretrained checkpoint (`brain_tumor_unet3d.pt`, `~5.4 MB`, `weights_only=True`), per-split evaluation (`train`/`val`/`test`), true foreground & nested **`WT / TC / ET` Dice**, radiological display.<br>**Runs both locally (`bmed365-2027` `uv` env, CPU/GPU) and in Google Colab.** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/mpMRI-glioma/01_medical_imaging.ipynb) |
| **Optional / Adv.** | **[`1-BRATS-3D-fastMONAI-extended.ipynb`](./1-BRATS-3D-fastMONAI-extended.ipynb)** | Extended multi-class 3D segmentation tutorial incorporating `10d_tutorial_multiclass_segmentation.ipynb` from [`fastMONAI`](https://fastmonai.no) (`MONAI UNet`, `4.81M` params).<br>**Run in Google Colab with a T4 GPU** (*Runtime → Change runtime type → T4 GPU*). Full 100-epoch training (`RUN_TRAINING = False` by default) takes ~4–6 h on T4. Note: `fastMONAI 0.5.4` (Jan 2026) supports Python `3.10–3.13` (not installed in the base `bmed365-2027` lockfile to keep setup lean). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/mpMRI-glioma/1-BRATS-3D-fastMONAI-extended.ipynb) |

*Large legacy 2024 `fastMONAI` `.pth`/`.pkl` checkpoints (`165.9 MB`) are excluded from Git tracking via `.gitignore` (see [data/README.md](./data/README.md) for dataset download notes).*

## Helper Package (`src/`)

- [`src/data_utils.py`](./src/data_utils.py) — MSD `Task01_BrainTumour` loading (`float32`), 50-case GitHub Release subset fetcher (`arvidl/BMED365-2026` `v1.0-data`), intensity normalization, and synthetic fallback.
- [`src/models.py`](./src/models.py) — 3D U-Net (`UNet3D`), soft `DiceLoss`, multi-class foreground `compute_dice_score()`, and nested BraTS `compute_brats_composite_dice()` (`WT`, `TC`, `ET`).
- [`src/visualization.py`](./src/visualization.py) — Radiological multi-planar slice & overlay plots.
