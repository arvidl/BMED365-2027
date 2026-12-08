# Lab 4: Computational Imaging in Biomedicine

*BMED365 — Computational Imaging, Modeling and AI in Biomedicine (Spring 2027, UiB & MMIV)*  
*Last updated: 2026-12-08 (2027 edition)*

Block 2 opens with **quantitative multidimensional bioimaging**: treating biomedical images as physical tensors $I(x, y, z, t, s)$ equipped with voxel-to-world geometry (`DICOM` LPS → `NIfTI` `RAS+` $4\times 4$ affines), scaling the course's unifying lens $y \approx f(\mathbf{X}; \theta)$ with overlap-based Dice loss ($\mathcal{L}_{\text{Dice}}$) and hybrid neurosymbolic constraints $\hat{y} = \mathcal{R}(f(\mathbf{X}; \theta), \mathcal{K})$ across **MRI**, **3D multiparametric glioma segmentation**, the **7T MRI Kiwi 3D Seed Challenge**, and **Imaging Mass Cytometry (IMC)**.

> **Course-Calendar Tip (Weeks 3–6):**
> - **Glioblastoma Team Project** (oral `Tue 26.01.2027`, PDF report `Thu 28.01.2027`) runs *before* the formal Lab 4 session (`Mon 08.02.2027, 08:15–10:00`). Preview [`02-mri-intro.ipynb`](./02-mri-intro.ipynb) and [`mpMRI-glioma/01_medical_imaging.ipynb`](./mpMRI-glioma/01_medical_imaging.ipynb) early alongside [Lab 3 `08-neurosymbolic-ai.ipynb`](../Lab3-GenAI-LLM/notebooks/08-neurosymbolic-ai.ipynb)!
> - **Individual Project digital poster** is due **`Tue 09.02.2027, 23:59`** (the evening *after* Lab 4). If your poster involves biomedical imaging, start exploring the Core notebooks during Weeks 4–5 (`25 Jan – 08 Feb`).
> - **AI Collaboration Policy (*Centaur / Cyborg vs. Conjurer*):** Use AI tools (`chat.uib.no`, Google Antigravity, Gemini, Claude, ChatGPT) to write, explain, and debug imaging code — **never** ask a chatbot to eyeball a slice and trust its integer count. Always verify label conventions (`dataset.json`), physical units, orientation (`RAS+`), and visual overlays, and record **AI Provenance** in submitted deliverables.

---

## Slides

Lab 4 covers **19 of 154 course syllabus codes (12.3%)** (`Y01–Y13` + `B01–B06`), unified by a concise 12-frame walkthrough Beamer deck:

| Slide Deck | Format | Scope |
|:---|:---|:---|
| **[`Beamer/main.pdf`](./Beamer/main.pdf)** ([`main.tex`](./Beamer/main.tex)) | Beamer PDF (12 frames, 16:9) | **Lab 4 live walkthrough** — unifying map across all 22 notebooks, label pitfalls, MRI physics & 105-min session plan |
| **[`Y-ComputationalImaging/main.pdf`](../Course-description-topics/Beamer/Y-ComputationalImaging/main.pdf)** | Topic Beamer PDF (`Y01–Y13`) | Core syllabus concepts: imaging pipeline, IMC, segmentation, `MedSAM`, VLMs, `DICOM→NIfTI`, Kiwi 7T |
| **[`B-ImageAnalysis/main.pdf`](../Course-description-topics/Beamer/B-ImageAnalysis/main.pdf)** | Topic Beamer PDF (`B01–B06`) | Companion syllabus concepts: MRI contrasts, BraTS, radiomics, `nnU-Net` & `MONAI` |
| **[`Kiwi-challenge/Beamer/main.pdf`](./Kiwi-challenge/Beamer/main.pdf)** | Beamer PDF (6 frames, 16:9) | Day-1 Kiwi 7T MRI teaser: poll, contrast inversion, semi-verifiability, 7-week red thread |
| **[Lab 4: Computational Imaging (S10)](https://docs.google.com/presentation/d/e/2PACX-1vQX01gO0c6tJ_TRz2OQjlFkwQXc0OsNSxnKRGUw58sLZp6uGy17txIy5aUbDSiBy3tABEmqfibNtNwV/pub?start=false&loop=false&delayms=3000)** | Google Slides | Course lecture slides (clickable cover below) |
| **[Brain Imaging (mpMRI) in Glioma](https://docs.google.com/presentation/d/e/2PACX-1vRGzmP6zmGLKR7W2l6lEHnG00dgGJglnQZDbZHAx3NaI-Rio9SBXnqW6sEAT_jZloshw0oZ8XtAgYSS/pub?start=false&loop=false&delayms=3000)** | Google Slides | Sub-module slides for `mpMRI-glioma/` |

[![Lab 4: Computational imaging (BMED365-2027)](assets/Lab4-slide-0_2027.png)](https://docs.google.com/presentation/d/e/2PACX-1vQX01gO0c6tJ_TRz2OQjlFkwQXc0OsNSxnKRGUw58sLZp6uGy17txIy5aUbDSiBy3tABEmqfibNtNwV/pub?start=false&loop=false&delayms=3000)

---

## Learning Objectives

After completing the Core and Recommended Lab 4 notebooks, you will be able to:

| Objective | Key Notebooks |
|:---|:---|
| Explain digital image tensors, dynamic range, convolution, DC-corrected Gabor wavelets, and IHC stain deconvolution (`rgb2hed`) | `01-imaging-intro` |
| Describe core MRI physics (Larmor, $T_1$/$T_2$, FLAIR, DWI/ADC), 2D $k$-space phase-encode undersampling/aliasing, and `DICOM` → `NIfTI` `RAS+` $4\times 4$ affines | `02-mri-intro`, `Kiwi 00–01` |
| Distinguish clinical brain-tumor label conventions (**HD-GLIO** `1=NE, 2=CE` vs. **MSD** `1=ED, 2=NCR/NET, 3=ET` vs. **BraTS** `1=NCR/NET, 2=ED, 4=ET`) and evaluate 3D segmentation with true foreground / nested `WT, TC, ET` Dice | `02-mri-intro`, `mpMRI-glioma/01` |
| Audit 3D instance segmentations without complete ground truth (**semi-verifiability**, Wicksell's fallacy, `STAPLE`, $\text{PQ} = \text{SQ}\times\text{RQ}$, wet-lab pectinase/pycnometry validation) | `Kiwi 02–03b` |
| Compare 3D Semantic/Instance U-Nets, promptable foundation models (`SAM 2.1`/`MedSAM`), and neurosymbolic priors (`LTN`) — plus multiplexed $1\,\mu\text{m}$ IMC proteomics (`arcsinh`, spillover compensation) | `Kiwi 04–07`, `03-imc-intro` |

---

## Complete Tiered Roadmap (All 22 Notebooks)

> **You do *not* need to complete all 22 notebooks!** All filenames stay unchanged (`90` notebooks repo-wide). Unless noted otherwise, notebooks run in the main **`bmed365-2027`** `uv` environment (`Python 3.12`, see root [README.md](../README.md#running-jupyter-notebooks)) or in **Google Colab**.

### 1. Pre-Lab & Core Foundations (7 notebooks — CPU, `~3–4 h` self-study)

| Tier | Notebook | Topic & Key Skills | Time | Launch |
|:---|:---|:---|:---:|:---:|
| **Pre-lab** | [00-test-installation.ipynb](./00-test-installation.ipynb) | Verify Lab 4 imports, runtime device (`cuda→mps→cpu`), DICOM/NIfTI & `rgb2hed` smoke test | `~5 min` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/00-test-installation.ipynb) |
| **Core** | [01-imaging-intro.ipynb](./01-imaging-intro.ipynb) | Digital imaging, intensity transforms, `fftconvolve` & Gabor wavelets, denoising, circular morphology, `rgb2hed` IHC, `blob_dog`, `regionprops` | `~45 min` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/01-imaging-intro.ipynb) |
| **Core** | [02-mri-intro.ipynb](./02-mri-intro.ipynb) | MRI physics box, multi-contrast DICOM/NIfTI, respiratory montage, phase-encode $k$-space undersampling (`R=1,2,4`), `RAS+` affines, MNI152, HD-GLIO (`1=NE, 2=CE`) | `~45 min` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/02-mri-intro.ipynb) |
| **Core** | [Kiwi `00`: DICOM → NIfTI](./Kiwi-challenge/notebooks/00-kiwi-dicom-to-nifti.ipynb) | Format history (`XITE/BIFF` → `DICOM` → `NIfTI/BIDS`), 128 Bruker 7T slices, $4\times 4$ `RAS+` affine synthesis | `~25 min` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/00-kiwi-dicom-to-nifti.ipynb) |
| **Core** | [Kiwi `01`: Explore](./Kiwi-challenge/notebooks/01-kiwi-explore.ipynb) | 7T $T_2$-weighted RARE contrast inversion, anisotropic spacing (`0.234×0.234×0.500 mm³`), partial-volume physics | `~20 min` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/01-kiwi-explore.ipynb) |
| **Core** | [Kiwi `02`: Seeds Explore](./Kiwi-challenge/notebooks/02-kiwi-seeds-explore.ipynb) | 16-bit vs. 8-bit LUTs, *Wicksell's fallacy*, Otsu vs. morphological top-hat, 2012 Mumford–Shah milestone | `~30 min` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/02-kiwi-seeds-explore.ipynb) |
| **Core** | [Kiwi `03`: Paradigms & Verification](./Kiwi-challenge/notebooks/03-kiwi-paradigms-and-verification.ipynb) | **Live walkthrough:** 3D segmentation ladder, quantitative "lesion load", 98-seed 3D Micro-GT & 4-panel semi-verifiability dashboard | `~30 min` | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/03-kiwi-paradigms-and-verification.ipynb) |

### 2. Recommended / Intermediate Track (4 notebooks — CPU or GPU, `~2–3 h`)

| Tier | Notebook | Topic & Key Skills | Hardware | Launch |
|:---|:---|:---|:---:|:---:|
| **Recommended** | [mpMRI `01_medical_imaging.ipynb`](./mpMRI-glioma/01_medical_imaging.ipynb) | 3D PyTorch U-Net on MSD `Task01_BrainTumour` (FLAIR/T1/T1gd/T2), compact pretrained checkpoint, nested `WT/TC/ET` Dice, WHO CNS5 caveat | CPU / GPU | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/mpMRI-glioma/01_medical_imaging.ipynb) |
| **Recommended** | [03-imc-intro.ipynb](./03-imc-intro.ipynb) *(+ [IMC.md](./IMC.md) primer)* | 37-channel human pancreatic islet IMC (Damond et al. 2019), `175Lu` vs. `175Yb` erratum, `arcsinh` + `magma` mosaic | CPU | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/03-imc-intro.ipynb) |
| **Intermediate** | [Kiwi `03b`: Interactive GT & STAPLE](./Kiwi-challenge/notebooks/03b-kiwi-interactive-gt-and-interrater.ipynb) | 3D Jupyter-widget delineator, inter-rater variability, **STAPLE** consensus, semantic Dice vs. Panoptic Quality ($\text{PQ}$) | CPU | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/03b-kiwi-interactive-gt-and-interrater.ipynb) |
| **Intermediate** | [Kiwi `04`: Semantic vs. Instance](./Kiwi-challenge/notebooks/04-kiwi-semantic-vs-instance.ipynb) | 3D PyTorch Semantic U-Net vs. multi-task distance/physical-flow Instance U-Net (`~11 s` MPS / T4 GPU) | GPU / CPU | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/04-kiwi-semantic-vs-instance.ipynb) |

### 3. Optional / Advanced Deep Dives (5 notebooks)

| Tier | Notebook | Topic & Environment Note | Hardware | Launch |
|:---|:---|:---|:---:|:---:|
| **Optional / Adv.** | [mpMRI `1-BRATS-3D-fastMONAI-extended.ipynb`](./mpMRI-glioma/1-BRATS-3D-fastMONAI-extended.ipynb) | Multi-class 3D BraTS `MONAI UNet` via Bergen `fastMONAI` (**Colab T4 GPU**; `RUN_TRAINING = False` guard) | **Colab T4** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/mpMRI-glioma/1-BRATS-3D-fastMONAI-extended.ipynb) |
| **Optional / Adv.** | [IMC `read-pat1-imc.ipynb`](./IMC-example/nbs/read-pat1-imc.ipynb) | Raw `.mcd` IMC data via `readimc` / `steinbock` (**local-only `bmed365imc` env**, Python 3.11; download `Patient1.zip` from Zenodo `7575859`) | **Local GUI** | *See [IMC-example/README.md](./IMC-example/README.md)* |
| **Optional / Adv.** | [Kiwi `05`: `SAM 2.1` & `MedSAM`](./Kiwi-challenge/notebooks/05-kiwi-promptable-foundation-models.ipynb) | Live promptable foundation models (`transformers >= 4.56.0`), patch-zooming, 3D video-memory propagation (`~130 s` MPS) | **MPS / T4** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/05-kiwi-promptable-foundation-models.ipynb) |
| **Optional / Adv.** | [Kiwi `06`: Frontier AI Capstone](./Kiwi-challenge/notebooks/06-kiwi-frontier-ai-paradigms.ipynb) | Pure-PyTorch **3D SSL**, **tri-oriented 3D U-Mamba**, **conditional flow-matching diffusion**, & **LTN neurosymbolic** (`~85–90 s` MPS) | **MPS / T4** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/06-kiwi-frontier-ai-paradigms.ipynb) |
| **Optional / Adv.** | [Kiwi `07`: Neurosymbolic AI](./Kiwi-challenge/notebooks/07-kiwi-neurosymbolic-ai.ipynb) | Focused deep dive: prior audits, `InstanceNorm3d` trap, LTN $p$-mean quantifiers, Bayes `Organ-GPS` (`~95 s` MPS) | **MPS / T4** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/notebooks/07-kiwi-neurosymbolic-ai.ipynb) |

### 4. MSc/PhD "Thesis + Code" Reference Package (6 companion notebooks — Optional)

Located in **[`Kiwi-challenge/docs/neurosymbolic-report/`](./Kiwi-challenge/docs/neurosymbolic-report/README.md)** — two full IMRAD LaTeX PDF monographs ([`neurosymbolic-kiwi-report.pdf`](./Kiwi-challenge/docs/neurosymbolic-report/neurosymbolic-kiwi-report.pdf) + [`canonical-kiwi-report.pdf`](./Kiwi-challenge/docs/neurosymbolic-report/canonical-kiwi-report.pdf)) backed by `kiwi_ns_lib.py` and six modular notebooks (`00_isotropic_reslicing_and_polar_alignment.ipynb` through `05_axiom_stress_tests_and_clinical_translation.ipynb`; `~17.4 min` combined on Apple Silicon MPS). Ideal as a methodological template for your Individual Project or MSc thesis.

*If GitHub's native viewer times out on a large notebook, prepend `https://nbviewer.jupyter.org/github/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/...` or launch directly in Google Colab.*

---

## Sub-Modules & Printable Guides

- **[`mpMRI-glioma/`](./mpMRI-glioma/README.md)** — 3D multiparametric glioma MRI (`01_medical_imaging.ipynb` + `1-BRATS-3D-fastMONAI-extended.ipynb`).
- **[`Kiwi-challenge/`](./Kiwi-challenge/README.md)** — Full 7T MRI 3D seed benchmark, [promptable-foundation-models guide](./Kiwi-challenge/docs/promptable-foundation-models.md), [frontier-ai-paradigms guide](./Kiwi-challenge/docs/frontier-ai-paradigms.md), [IMRAD technical reports](./Kiwi-challenge/docs/neurosymbolic-report/README.md), and the shared `Lab 4 ↔ Lab 5` [Multi-Scale Atlas](../Lab5-Comp-Mod/Kiwi-challenge/notebooks/00a-kiwi-anatomical-and-physiological-atlas.ipynb).
- **[`IMC-example/`](./IMC-example/README.md)** & **[`IMC.md`](./IMC.md)** — Isolated `bmed365imc` sub-environment (`readimc`/`steinbock`) and conceptual IMC primer.

---

## Suggested Live Session Schedule (Mon 08.02.2027, 08:15–10:00 — 105 min)

| Time | Duration | Activity |
|:---|:---:|:---|
| `08:15–08:30` | 15 min | Walkthrough slides ([`Beamer/main.pdf`](./Beamer/main.pdf)): imaging pipeline & label-convention pitfalls |
| `08:30–08:50` | 20 min | Live demo: [`01-imaging-intro`](./01-imaging-intro.ipynb) (Gabor/IHC) & [`02-mri-intro`](./02-mri-intro.ipynb) ($k$-space, HD-GLIO) |
| `08:50–09:05` | 15 min | *Break + Individual Project poster Q&A* |
| `09:05–09:25` | 20 min | [`mpMRI-glioma/01_medical_imaging`](./mpMRI-glioma/01_medical_imaging.ipynb): 3D U-Net BraTS & WHO CNS5 bridge |
| `09:25–09:45` | 20 min | [`Kiwi 03`](./Kiwi-challenge/notebooks/03-kiwi-paradigms-and-verification.ipynb): 4-panel semi-verifiability & tour of `04–07` |
| `09:45–10:00` | 15 min | [`03-imc-intro`](./03-imc-intro.ipynb) spatial proteomics preview & wrap-up toward Lab 5 |

---

## How Lab 4 Connects to the Rest of BMED365

- **← [Quick Start](../Lab-QuickStart/README.md) & [Lab 0–1](../Lab0-ML/README.md):** Extends 2D pixel arrays, classical features, and spatial graphs into volumetric 3D coordinates.
- **← [Lab 2 (Deep Learning)](../Lab2-DL/README.md):** Scales 2D classification (`Part A`, `C`, `D1`) to **3D multi-class semantic and instance segmentation** with Dice loss & Panoptic Quality.
- **← [Lab 3 (GenAI & Neurosymbolic AI)](../Lab3-GenAI-LLM/README.md):** Pairs `mpMRI-glioma` volumetric outputs with WHO CNS5 molecular reasoning in [`08-neurosymbolic-ai.ipynb`](../Lab3-GenAI-LLM/notebooks/08-neurosymbolic-ai.ipynb) and connects language Transformers to promptable vision models (`SAM 2.1`/`MedSAM`).
- **↔ [Team Project](../Team-project/README.md) & [Individual Project](../Individual-project/README.md):** Methodological backbone for quantitative glioblastoma imaging and a self-contained benchmark dataset for digital posters.
- **→ [Lab 5 (Computational Modeling)](../Lab5-Comp-Mod/README.md):** Reverses the arrow on the *exact same* 7T kiwifruit MRI (zero duplicated data) in [`Lab5-Comp-Mod/Kiwi-challenge`](../Lab5-Comp-Mod/Kiwi-challenge/README.md) (morphogenesis PDEs & synthetic Bloch-MRI Digital Twin), and links IMC to tumor–immune spatial point processes.

---

## Learning Motivations, Readings & Repositories

### Videos (ordered by duration)
- *Uncovering Cellular Networks by Imaging Mass Cytometry* — [Bernd Bodenmiller](https://scholar.google.com/citations?user=-crrFJYAAAAJ&hl=en), UZH & ETH Zurich [[YouTube](https://youtu.be/j3DSbg-oB8w?si=0PDiQHuHfvlUy26j)] (`27:45`) · [Bodenmiller Lab](https://www.bodenmillerlab.com) · [GitHub](https://github.com/BodenmillerGroup)
- *The Future of Computational Imaging* — [Gordon Wetzstein](https://scholar.google.com/citations?user=VOf45S0AAAAJ&hl=en), Stanford University [[YouTube](https://youtu.be/Vw6DdUAnRXU?si=1-CFfE628stSrFBe)] (`35:48`) · [Computational Imaging Lab](https://www.computationalimaging.org)

### Readings
- Ma J et al. *Segment anything in medical images.* *Nature Communications* 2024;15:654 ([DOI](https://doi.org/10.1038/s41467-024-44824-z), CC-BY-4.0) · [MedSAM GitHub](https://github.com/bowang-lab/MedSAM)
- Tian D et al. *The role of large language models in medical image processing: a narrative review.* *Quant Imaging Med Surg* 2024;14(1):1108–1121 ([article](https://qims.amegroups.org/article/view/119330/html))
- Karimi E et al. *Single-cell spatial immune landscapes of primary and metastatic brain tumours.* *Nature* 2023;614:555–563 ([DOI](https://doi.org/10.1038/s41586-022-05680-3) · [PMC9931580](https://pmc.ncbi.nlm.nih.gov/articles/PMC9931580/), CC-BY)
- Hu M et al. *Advancing medical imaging with language models: A journey from n-grams to ChatGPT.* *arXiv* 2023 ([arXiv:2304.04920](https://arxiv.org/abs/2304.04920))
- Srivastav S et al. *ChatGPT in radiology: The advantages and limitations of artificial intelligence for medical imaging diagnosis.* *Cureus* 2023;15(7):e41435 ([PMC10404120](https://pmc.ncbi.nlm.nih.gov/articles/PMC10404120/), CC-BY-4.0)
- Damond N et al. *A map of human Type 1 diabetes progression by imaging mass cytometry.* *Cell Metabolism* 2019;29(3):755–768 ([DOI](https://doi.org/10.1016/j.cmet.2018.11.014))

### Open-Source Tools & Inspiration
- [`segmentation_models.pytorch`](https://github.com/qubvel/segmentation_models.pytorch) (Pavel Iakubovskii) — PyTorch segmentation architectures
- [`AI_is_Math`](https://github.com/YoniChechik/AI_is_Math) (Yoni Chechik, MIT) — computer vision & deep learning math notebooks
- [*152 Visual Phenomena & Optical Illusions*](https://michaelbach.de/ot) (Michael Bach)
