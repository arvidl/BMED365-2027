# Lab 2: Deep Learning (DL)

In this lab, we explore concepts, implementations, and critical biomedical pitfalls of **deep learning** across **21 PyTorch-based Jupyter notebooks** (organized into 6 prioritized parts, **A–F**).

Returning to BMED365's unifying equation:

$$y \approx f(\mathbf{X}; \theta)$$

where **Lab 0** learned $f$ from handcrafted tabular features (`scikit-learn`) and **Lab 1** mapped patients into relational similarity graphs $G = (V, E, W)$, **Lab 2** replaces manual feature engineering with **deep compositional representations** $f = f_L \circ \cdots \circ f_1$ whose parameters $\theta$ (millions of weights and biases) are learned directly from raw images, ECG waveforms, brain MRI slices, or small-$N$ clinical tables via gradient descent and backpropagation.

---

## Learning Objectives

Covers core deep-learning syllabus topics **`D01–D13`** (13 items) and connects directly to **`X04` / `X06`** (SHAP & Grad-CAM explainability) and **`B01–B06`** (medical image analysis, deepened in Lab 4):

| Topic | Syllabus Codes | Learning Objective |
|-------|:--------------:|-------------------|
| **Neural networks** | `D01–D03` | Compare biological neurons (Hodgkin–Huxley) with artificial neurons, MLPs, and activation functions (ReLU, sigmoid) |
| **Learning & optimization** | `D04–D07` | Explain forward propagation, backpropagation, gradient descent stability, learning rates, and loss functions (cross-entropy, MSE) |
| **CNNs & regularization** | `D08–D11` | Build and train 1D/2D convolutional neural networks (`PyTorch` / `Lightning`), pooling, BatchNorm, and dropout |
| **Transfer learning & ViT** | `D12–D13` | Apply pretrained backbones (`ResNet18`), explore `MedMNIST`, and contrast CNNs with Vision Transformers (`ViT`) |
| **Biomedical rigor** | `B01–B06` | Diagnose **patient-level data leakage** (ECG DS1/DS2, Parkinson's speakers), class imbalance, and modality confounding |
| **Explainable AI & ethics** | `X04`, `X06` | Apply **Grad-CAM** and **SHAP** critically, and interpret emotion-recognition ethics under **EU AI Act Art. 5(1)(f)** and **MDR** |

---

## Slides

| File / Link | Description |
|:------------|:------------|
| [Beamer/main.pdf](Beamer/main.pdf) | **Lab 2 walkthrough** ([source](Beamer/main.tex)): 12-frame guide to the 21 notebooks, live-session plan, four silent biomedical DL traps, Grad-CAM/SHAP, EU AI Act, TabPFN & course bridges |
| [D-DeepLearning/main.pdf](../Course-description-topics/Beamer/D-DeepLearning/main.pdf) | Course topic slides: Deep Learning (`D01–D13`) |
| [B-ImageAnalysis/main.pdf](../Course-description-topics/Beamer/B-ImageAnalysis/main.pdf) | Companion topic slides: Medical Image Analysis (`B01–B06`, also used in Lab 4) |
| [X-XAI/main.pdf](../Course-description-topics/Beamer/X-XAI/main.pdf) | Companion topic slides: Explainable AI (`X01–X08`, esp. `X04` SHAP & `X06` Grad-CAM) |
| [Google Slides (S07, 2027)](https://docs.google.com/presentation/d/e/2PACX-1vQ1vgZxYk020gj0LgsdkTYl3sA23wvEIguTq1JhTrOXYfjcqTNOLefM0WW0luomCGFtOHufgD3RAVs7/pub?start=false&loop=false&delayms=3000) | Live lecture presentation (visual slides & video references) |

---

## Prioritization Guide

Notebooks are organized into **6 parts (A–F)** with clear prioritization. **You do *not* need to finish all 21 notebooks!** Start with the core material and continue based on time and interest — practicing ***Productive Friction*** (predict outputs and attempt modifications yourself before revealing hints or opening solutions).

### Recommended Learning Path for Biomedicine Students

```text
1. In class (Fri 15 Jan):  Follow live demos + run A5 (MLP) and A6 (CNN) hands-on
2. Core self-study:        Part B (B1–B4: NN theory, heart disease, ECG DS1/DS2 leakage) + A1
3. Recommended deep dive:  Part C (C1–C4/C4a: full CNN loop, Grad-CAM, ResNet18, MedMNIST, ViT)
                           and Part D (D1: OASIS-1 structural brain MRI)
4. Optional / advanced:    Part A2–A4 (Lightning, data formats, RF baseline),
                           Part E (FER2013 ethics & EU AI Act), Part F (TabPFN foundation model)
```

---

## Notebook Overview

All 21 notebooks run in **Google Colab** (recommended: enable **Runtime → Change runtime type → T4 GPU → Save** for CNN/TabPFN notebooks) or locally using the root `uv` environment (`bmed365-2027` kernel in **Google Antigravity**, JupyterLab, VS Code, or Cursor; see the main [README](../README.md)).

### PART A: MNIST Foundation

| Priority | Notebook | Description | Colab |
|:--------:|:---------|:------------|:------|
| **1** | [A1-CNN-intro](notebooks/A1-CNN-intro.ipynb) | Conceptual intro to CNNs with biomedical analogies (untrained layer visualiser) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/A1-CNN-intro.ipynb) |
| 3 | [A2-PyTorch-Lightning](notebooks/A2-PyTorch-Lightning.ipynb) | Introduction to PyTorch and PyTorch Lightning (2D X-ray & 1D EEG toy demos) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/A2-PyTorch-Lightning.ipynb) |
| 3 | [A3-MNIST-datacollection](notebooks/A3-MNIST-datacollection.ipynb) | Data collection, compression (`.csv.gz`), and storage comparison | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/A3-MNIST-datacollection.ipynb) |
| 3 | [A4-MNIST-Random-Forest](notebooks/A4-MNIST-Random-Forest.ipynb) | Classical ML baseline (`scikit-learn` Random Forest, connecting to Lab 0) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/A4-MNIST-Random-Forest.ipynb) |
| **1** | [A5-MNIST-MLP](notebooks/A5-MNIST-MLP.ipynb) | **Live hands-on:** First neural network (MLP `256–128`, ~235k params) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/A5-MNIST-MLP.ipynb) |
| **1** | [A6-MNIST-CNN](notebooks/A6-MNIST-CNN.ipynb) | **Live hands-on:** 2D CNN on MNIST (~1.2M params, *use T4 GPU in Colab*) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/A6-MNIST-CNN.ipynb) |

### PART B: Neural Networks – Theory and Biomedical Applications

| Priority | Notebook | Description | Colab |
|:--------:|:---------|:------------|:------|
| **1** | [B1-nn-intro](notebooks/B1-nn-intro.ipynb) | Biological (Hodgkin–Huxley) vs. artificial neurons & activation functions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/B1-nn-intro.ipynb) |
| **1** | [B2-learning-in-nn](notebooks/B2-learning-in-nn.ipynb) | How neural networks learn: loss, backpropagation & gradient-descent stability | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/B2-learning-in-nn.ipynb) |
| **1** | [B3-heart-disease-classification](notebooks/B3-heart-disease-classification.ipynb) | Tabular heart disease classification (UCI Cleveland, `n=297`, 3-way split & baseline) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/B3-heart-disease-classification.ipynb) |
| **1** | [B4-ECG-arrhythmia-CNN](notebooks/B4-ECG-arrhythmia-CNN.ipynb) | 1D CNN on MIT-BIH ECG: **leaky beat-level vs. inter-patient (DS1/DS2) split** | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/B4-ECG-arrhythmia-CNN.ipynb) |

### PART C: CNN Image Classification & Grad-CAM

> **Google Colab note:** `C1`, `C2`, and `C3` pass saved intermediate files (`flower_data_info.pkl`, `trained_flower_model.pth`, `training_history.pkl`) from one notebook to the next. Because each Colab tab gets its own temporary VM, mount Google Drive (`drive.mount('/content/drive')`) and use the shared `BMED365_Lab2_PartC` folder (instructions inside `C1`–`C3`), or run Part C locally with `uv`. Enable **T4 GPU** in `C2` and `C4a`.

| Priority | Notebook | Description | Colab |
|:--------:|:---------|:------------|:------|
| **2** | [C1-cnn-environment-architecture](notebooks/C1-cnn-environment-architecture.ipynb) | Setup, `flower_photos` (3,670 images), deterministic split & CNN architecture | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/C1-cnn-environment-architecture.ipynb) |
| **2** | [C2-cnn-training](notebooks/C2-cnn-training.ipynb) | Full PyTorch training loop, early stopping, LR scheduler & model checkpointing | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/C2-cnn-training.ipynb) |
| **2** | [C3-cnn-testing-gradcam](notebooks/C3-cnn-testing-gradcam.ipynb) | Test evaluation, confusion matrix & **Grad-CAM** spatial explainability (`X06`) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/C3-cnn-testing-gradcam.ipynb) |
| **2** | [C4-cnn-conclusion](notebooks/C4-cnn-conclusion.ipynb) | Reading synthesis, glossary, exercises & `fastMONAI` pointers (0 code cells) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/C4-cnn-conclusion.ipynb) |
| 📝 | [C4a-cnn-conclusion-solutions](notebooks/C4a-cnn-conclusion-solutions.ipynb) | **Worked solutions:** Transfer learning (`ResNet18`), `MedMNIST`, `SimpleViT` & ethics | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/C4a-cnn-conclusion-solutions.ipynb) |

### PART D: Medical Image Analysis (Brain MRI)

| Priority | Notebook | Description | Colab |
|:--------:|:---------|:------------|:------|
| **2** | [D1-MRI-dementia-classification](notebooks/D1-MRI-dementia-classification.ipynb) | OASIS-1 structural MRI (`n=235` unique older adults), 2D CNN, ROC/AUC & caveats | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/D1-MRI-dementia-classification.ipynb) |

### PART E: Emotion Recognition – Technical & Ethical Critique (FER2013)

> **Dataset & Google Colab note:** Because **FER2013** (35,887 web-scraped facial JPGs, 7 emotions) consists of unconsented, non-commercial images, the raw JPGs are **not redistributed in this public repository** (ignored via `.gitignore` at `Lab2-DL/data/emotions/FER2013/`). To re-run training (`E1`–`E2`) in Colab or locally, download `msambare/fer2013` on demand using your own Kaggle credentials (via **Colab Secrets** `KAGGLE_USERNAME` / `KAGGLE_KEY` or `~/.kaggle/kaggle.json`). Like Part C, `E1` → `E2` → `E3` share model weights (`best_emotion_model.pth`) via Google Drive (`MyDrive/BMED365_Lab2_PartE`) in Colab — a pretrained 7-class checkpoint is also included at `notebooks/models/best_emotion_model.pth` for direct inspection in `E3`. Pay special attention to the **Barrett et al. (2019)** scientific critique and **EU AI Act Art. 5(1)(f)**!

| Priority | Notebook | Description | Colab |
|:--------:|:---------|:------------|:------|
| 3 | [E1-emotions-building](notebooks/E1-emotions-building.ipynb) | 7-class FER2013 data setup, MD5 deduplication, provenance & CNN architecture | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/E1-emotions-building.ipynb) |
| 3 | [E2-emotions-training](notebooks/E2-emotions-training.ipynb) | Class-weighted training, calibration & **EU AI Act** legal analysis (`Reg. 2024/1689`) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/E2-emotions-training.ipynb) |
| 3 | [E3-emotions-evaluation](notebooks/E3-emotions-evaluation.ipynb) | Evaluation, resized 48×48 Grad-CAM, ICML 2013 benchmark & ethical reflection | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/E3-emotions-evaluation.ipynb) |

### PART F: TabPFN – Foundation Model for Tabular Data (Advanced)

> **Authentication note:** `tabpfn >= 6.x` defaults to gated `Prior-Labs/tabpfn_2_5` weights (requires a free Hugging Face account + terms acceptance + `HF_TOKEN`). Both `F1` and `F2` **automatically fall back to ungated `TabPFN v2` (`ModelVersion.V2`)** when no `HF_TOKEN` is configured, so they run out of the box in Colab!

| Priority | Notebook | Description | Colab |
|:--------:|:---------|:------------|:------|
| 4 | [F1-TabPFN-intro](notebooks/F1-TabPFN-intro.ipynb) | In-context learning for tabular data, speaker-grouped Parkinson's CV, regression & SHAP | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/F1-TabPFN-intro.ipynb) |
| 4 | [F2-TabPFN-neuro](notebooks/F2-TabPFN-neuro.ipynb) | DARWIN AD handwriting, **TCGA Glioma** (`IDH1` SHAP), & Bonn EEG confounding | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab2-DL/notebooks/F2-TabPFN-neuro.ipynb) |

---

## Priority Levels

| Priority | Description | Estimated Self-Study Time |
|:--------:|:------------|:-------------------------:|
| **1 (core)** | Essential for learning objectives – everyone should complete | 4–5 hours |
| **2 (recommended)** | Important elaboration, especially CNNs, Grad-CAM, ViT & brain MRI | 3–4 hours |
| **3 (optional)** | Supplementary material based on interest | 2–3 hours |
| **4 (advanced)** | Frontier tabular foundation models (`TabPFN`) | 1–2 hours |

---

## How Lab 2 Connects to the Rest of BMED365

- **← [Lab 0 (ML)](../Lab0-ML/README.md) & [Quick Start](../Lab-QuickStart/README.md):** Extends classical row-wise ML ($y \approx f(\mathbf{X}; \theta)$) from `scikit-learn` baselines (`A4`, `B3`) to learned hierarchical features in PyTorch.
- **← [Lab 1 (Network Science & PSN)](../Lab1-NetworkSci-PSN/README.md):** Transitions from patient similarity graphs to artificial neural architectures (and sets up transformer self-attention as a soft weighted graph over tokens).
- **→ [Lab 3 (GenAI & LLMs)](../Lab3-GenAI-LLM/README.md):** `C4a` (`SimpleViT`) and `F1`–`F2` (`TabPFN` in-context learning) introduce **Transformers** right before Lab 3's `02-transformer-architecture`; `C3`/`E3`/`F2` feed `05-xai-explainable-ai`; `E2` feeds `06-ai-ethics-medicine` (EU AI Act).
- **→ [Block 1 Team Project (Glioblastoma)](../Team-project/README.md):** `D1` (structural brain MRI), `C4` (`fastMONAI`), and `F2` (TCGA glioma `IDH1`/`ATRX`/`TP53` + WHO CNS5 2021 caveat) directly support your brain-tumor precision-medicine research plan.
- **→ [Lab 4 (Computational Imaging)](../Lab4-Comp-Imag/README.md):** Scales 2D classification here (`C`, `D1`) to **3D mpMRI brain-tumor segmentation** (`U-Net`, `MONAI`/`fastMONAI`), the **Kiwi 7T MRI 3D Seed Challenge**, and **Imaging Mass Cytometry**.
- **→ [Lab 5 (Computational Modeling)](../Lab5-Comp-Mod/README.md):** Revisit `B1`'s Hodgkin–Huxley neuron in depth inside [`01-action-potentials.ipynb`](../Lab5-Comp-Mod/notebooks/01-action-potentials.ipynb).
- **→ [Home Exam](../Exam/README.md):** Exam topics directly include *Deep learning and overfitting*, *MRI technology*, *$y \approx f(\mathbf{X}; \theta)$*, *ML in diagnosis*, and *AI ethics & trustworthy AI* (no coding required on exam).

---

## Getting Started

### Google Colab (1-Click, No Local Install)

1. Click the **Open In Colab** badge for the notebook you want to run.
2. For CNN / MRI / TabPFN training (`A6`, `B4`, `C2`, `C4a`, `D1`, `E2`, `F1`, `F2`), choose **Runtime → Change runtime type → T4 GPU → Save**.
3. Run cells sequentially with `Shift+Enter` (read outputs before advancing!).

### Local Execution (`uv` + Antigravity / JupyterLab / VS Code / Cursor)

```bash
# From the repository root (see the main README for installing uv)
uv sync
uv run jupyter lab
```

Or open the repository directly in **Google Antigravity**, **VS Code**, or **Cursor** and select the **`bmed365-2027`** kernel (`name: "python3"`). *Never run `pip install` inside `.venv`.*

---

## Learning Resources

### Videos (Sorted by Duration)

| Video | Author | Duration |
|:------|:-------|:--------:|
| [What is Deep Learning?](https://youtu.be/6M5VXKLf4D4) | Simplilearn | 6 min |
| [But what is a neural network?](https://youtu.be/aircAruvnKk) | 3Blue1Brown | 19 min |
| [Gradient descent, how neural networks learn](https://youtu.be/IHZwWFHWa-w) | 3Blue1Brown | 21 min |
| [What is backpropagation really doing?](https://youtu.be/Ilg3gGewQ5U) | 3Blue1Brown | 13 min |
| [Building micrograd](https://youtu.be/VMj-3S1tku0) | Andrej Karpathy | 2.5 h |

### Courses and Frameworks

- [MIT 6.S191: Introduction to Deep Learning](https://introtodeeplearning.com)
- [Stanford CS231n: Deep Learning for Computer Vision](https://cs231n.stanford.edu)
- [Learn PyTorch](https://learnpytorch.io)
- [MONAI](https://monai.io) & [fastMONAI](https://fastmonai.no) (Bergen-based 3D medical imaging)
- [MedMNIST v3](https://medmnist.com) (18 lightweight 2D/3D biomedical datasets)

---

## Structure

```text
Lab2-DL/
├── README.md
├── Beamer/           # 12-frame Lab 2 walkthrough slide deck (main.tex / main.pdf)
├── assets/           # Illustrations (e.g. Waldrop 2019 PNAS figure)
├── data/             # Example MNIST PNG & Bonn EEG zips (large datasets gitignored)
├── resources/        # Saved notebook illustrations
└── notebooks/
    ├── A1–A6         # MNIST foundation (A5, A6: live hands-on)
    ├── B1–B4         # NN theory & biomedical applications (ECG DS1/DS2)
    ├── C1–C4, C4a    # CNN pipeline, Grad-CAM & worked solutions (MedMNIST, ViT)
    ├── D1            # Structural brain MRI dementia classification (OASIS-1)
    ├── E1–E3         # FER2013 emotion recognition & EU AI Act critique
    ├── F1–F2         # TabPFN tabular foundation model (advanced)
    └── models/       # Pretrained 7-class FER2013 weights (best_emotion_model.pth)
```

---

## Lab 2 Deep Learning – Tentative Time Schedule

**Date:** Friday, January 15, 2027  
**Time:** 08:15 – 13:00 (4h 45min)  
**Location:** 9a110bp  
**Instructor:** Arvid Lundervold  
**Course:** BMED365

### Recommended Short Videos for Integration

| Video | Author | Duration | Best Used |
|:------|:-------|:--------:|:----------|
| [What is Deep Learning?](https://youtu.be/6M5VXKLf4D4) | Simplilearn | 6 min | Opening (08:30) |
| [But what is a neural network?](https://youtu.be/aircAruvnKk) | 3Blue1Brown | 19 min | After intro lecture |
| [Neural Networks Explained](https://youtu.be/GvQwE2OhL8I) | StatQuest | 10 min | Alternative opener |
| [Gradient Descent, Step-by-Step](https://youtu.be/sDv4f4s2SB8) | StatQuest | 10 min | Before B2 notebook |
| [What is backpropagation?](https://youtu.be/Ilg3gGewQ5U) | 3Blue1Brown | 13 min | With Part B theory |
| [CNN Explainer](https://youtu.be/JboZfxUjLSk) | Computerphile | 12 min | Before A6/CNN hands-on |

### Detailed Schedule

#### 08:15 – 08:30 | Welcome and Setup (15 min)
- Course overview, learning objectives & walkthrough roadmap ([Beamer/main.pdf](Beamer/main.pdf))
- Verify Colab (T4 GPU!) / local `bmed365-2027` environment setup
- Discord channel for questions

#### 08:30 – 09:15 | Lecture: Deep Learning Fundamentals (45 min)
- **Video:** "What is Deep Learning?" (Simplilearn, 6 min) – opener
- **Slides:** [Lab 2 Beamer](Beamer/main.pdf) · [D-DeepLearning](../Course-description-topics/Beamer/D-DeepLearning/main.pdf) · [Google Slides (S07)](https://docs.google.com/presentation/d/e/2PACX-1vQ1vgZxYk020gj0LgsdkTYl3sA23wvEIguTq1JhTrOXYfjcqTNOLefM0WW0luomCGFtOHufgD3RAVs7/pub?start=false&loop=false&delayms=3000)
- AI / ML / DL hierarchy & extending $y \approx f(\mathbf{X}; \theta)$
- Biological vs. artificial neurons
- **Video:** "But what is a neural network?" (3Blue1Brown, 19 min) – visual intuition

#### 09:15 – 09:25 | Break (10 min)

#### 09:25 – 10:15 | Part B: Neural Networks Theory (50 min)
- **`B1-nn-intro`** – Neural networks in humans and machines (demo + discussion)
- **Video option:** "What is backpropagation?" (3Blue1Brown, 13 min)
- **`B2-learning-in-nn`** – Backpropagation, gradient descent & step-size stability (live demo)
- Interactive Q&A on learning mechanisms

#### 10:15 – 10:25 | Break (10 min)

#### 10:25 – 11:00 | Part A: CNN Introduction and MLP (35 min)
- **`A1-CNN-intro`** – Conceptual intro with biomedical analogies (walkthrough)
- **`A5-MNIST-MLP`** – Students run their first neural network model (**hands-on**)
- Compare MLP vs. CNN architecture

#### 11:00 – 11:30 | Lunch (30 min)

#### 11:30 – 12:15 | CNN and Biomedical Applications (45 min)
- **Video option:** CNN Explainer (Computerphile, 12 min) – visual intro to convolutions
- **`A6-MNIST-CNN`** – 2D CNN on MNIST (**hands-on**, T4 GPU)
- **`B3-heart-disease-classification`** – Tabular heart disease prediction (demo)
- **`B4-ECG-arrhythmia-CNN`** – 1D CNN ECG: beat-level leakage vs. inter-patient DS1/DS2 (demo/discussion)

#### 12:15 – 12:25 | Break (10 min)

#### 12:25 – 12:50 | Advanced Topics Preview (25 min)
- **`C3-cnn-testing-gradcam`** – Explainable AI with Grad-CAM (demo)
- **`D1-MRI-dementia-classification`** – Structural brain MRI preview (demo)
- Pointers to `C4a` (MedMNIST, ViT), `Part E` (EU AI Act), and `Part F` (TabPFN) for self-study

#### 12:50 – 13:00 | Summary and Q&A (10 min)
- Key takeaways & common biomedical DL pitfalls
- Bridge to Lab 3 (Tue 19 Jan) & Block 1 Team Project (Glioblastoma)
- Optional home deep-dive: Karpathy's *"Building micrograd"* (2.5 h)

### Time Summary

| Activity | Duration |
|----------|----------|
| Lectures, videos, and demonstrations (`15 + 45 + 50 + 25 + 10 min`) | 2h 25min |
| Combined hands-on & application blocks (`35 + 45 min`, incl. `A5`/`A6` runs) | 1h 20min |
| Breaks (3 × 10 min) | 30 min |
| Lunch | 30 min |
| **Total (08:15 – 13:00)** | **4h 45min** |

### Notebook Priority for Session

In class (4h 45m), we focus on **live demos** plus **hands-on runs of `A5` and `A6`** — do *not* try to finish all 7 Priority-1 notebooks during the session itself; complete the remaining core notebooks (`A1`, `B1`–`B4`) as self-study afterward.

| In-Class Hands-On | In-Class Demo + Self-Study Core | Self-Study Recommended / Optional |
|-------------------|---------------------------------|-----------------------------------|
| **`A5`, `A6`** (run hands-on in session) | **`A1`, `B1`, `B2`, `B3`, `B4`** (demo in class; work through afterward) | **`C1–C4`, `C4a`, `D1`** (recommended; `C3` & `D1` demoed); **`A2–A4`, `E1–E3`, `F1–F2`** (optional) |

---

## AI-Assisted Learning

Example prompts to explore in *Centaur/Cyborg* mode (e.g., via UiB-internal **https://chat.uib.no**, Gemini, ChatGPT, or Claude):
- _Why does random beat-level splitting inflate MIT-BIH ECG accuracy compared with an inter-patient DS1/DS2 split?_
- _Explain the difference between raw input-gradient saliency maps and true Grad-CAM ($\text{ReLU}(\sum_k \alpha_k^c A^k)$)._
- _Why does `model.state_dict().copy()` fail to preserve the best early-stopping checkpoint in PyTorch?_
- _How does TabPFN's in-context learning compare to fitting a Random Forest or fine-tuning a CNN on $n = 200$ clinical samples?_

---

Developed by Arvid Lundervold, Department of Biomedicine & MMIV, University of Bergen.
