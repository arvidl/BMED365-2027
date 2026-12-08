# Lab 1: Network Science and Patient Similarity Networks (PSN)

This lab provides a practical, example-based introduction to **graph theory**, **network science**, and **Patient Similarity Networks (PSN)** using *NetworkX*.

While **Lab 0** mapped each patient row independently via BMED365's unifying equation $y \approx f(\mathbf{X}; \theta)$, **Lab 1** moves into *relational space*:

$$G = (V, E, W), \qquad w_{ij} = s_{ij} = \kappa(\mathbf{x}_i, \mathbf{x}_j) \in [0, 1]$$

where each patient is a node $v_i \in V$, edges connect similar patients, and edge weights $w_{ij}$ quantify pairwise similarity across clinical, neuroimaging, or cognitive features.

---

## Learning Objectives

Covers **18 syllabus topics** (`N01–N10` and `P01–P08`, including 9 Core items):

| Topic | Learning Objective |
|-------|-------------------|
| **Graph theory** (`N01–N03`) | Define a graph (nodes, edges) and distinguish undirected/directed and weighted/unweighted graphs |
| **Adjacency matrices** (`N04`) | Represent binary and weighted graphs as matrices and inspect symmetry vs. asymmetry |
| **Network science** (`N05–N08`) | Calculate and interpret degree, weighted strength, betweenness *(using distance!)*, closeness, eigenvector centrality, clustering coefficient, and density |
| **NetworkX** (`N10`) | Build, manipulate, analyze, visualize, and save/load networks in Python (`NetworkX`) |
| **Similarity calculation** (`P03`) | Compute pairwise similarity for continuous and mixed data (Euclidean, Manhattan, Cosine, Gaussian RBF kernel, Simple Matching, Jaccard, Gower) |
| **Patient similarity networks** (`P01–P05`) | Standardize features, apply threshold or $k$-NN sparsification, and construct interpretable PSNs from clinical data |
| **Community detection** (`N09`, `P06`) | Apply the Louvain algorithm, interpret modularity $Q$, and evaluate partitions with ARI/NMI *(avoiding naive purity pitfalls)* |
| **Multimodal PSN & validation** (`P07–P08`) | Balance heterogeneous modalities via late fusion ($S_{\text{fused}} = \alpha S_1 + (1-\alpha)S_2$), report null findings honestly, and avoid post-clustering double-dipping |

---

## New to Python? (Pacing for Week 1)

Lab 1 shares Friday's **2h 45m** session (Fri 08 Jan, 10:15–13:00) with **Lab 0**, *four days before* the live [**Quick Start: AI-Assisted Python Programming**](../Lab-QuickStart/README.md) workshop and debugging clinic (**Tue 12 Jan, Week 2**). You do **not** need to finish all 8 notebooks in one sitting!

- **Recommended Week 1 pre-work (~30–45 min):** Open the Quick Start notebook in **1-click Google Colab** and run **Modules 1–2** (and optionally **Module 5**, which previews NetworkX and PSNs).
- **Minimum Core path (~1.5 h):** Run `00` → `01` → `02` top-to-bottom in Colab, then pick **one** clinical application (`03` IBS **or** `04` WAIS-IV) as follow-up.
- **Bring questions** to the live **Tue 12 Jan** Quick Start clinic, where Module 5 consolidates Lab 1.

---

## Slides

| File / Link | Description |
|:------------|:------------|
| [Beamer/main.pdf](Beamer/main.pdf) | **Lab 1 walkthrough** ([source](Beamer/main.tex)): roadmap of the 8 notebooks, 3 silent PSN traps, IBS real-data null result, `P08` late fusion & course bridges |
| [N-GraphTheory/main.pdf](../Course-description-topics/Beamer/N-GraphTheory/main.pdf) | Course topic slides: Graph Theory & Network Science (`N01–N10`) |
| [P-PSN/main.pdf](../Course-description-topics/Beamer/P-PSN/main.pdf) | Course topic slides: Patient Similarity Networks (`P01–P08`) |
| [Google Slides (S05, 2027)](https://docs.google.com/presentation/d/e/2PACX-1vTGlb33QLg_uIJ1a_abJKemS1_clBrsH5k8VNl7w-X2ywdjafvFzxV57BWEIIlg_0rBeafZyyRtCi-K/pub?start=false&loop=false&delayms=3000) | Live lecture presentation (visual slides) |

[![Lab 1: Network Science and Patient Similarity Networks (BMED365-2027)](assets/Lab1-slide0.png)](https://docs.google.com/presentation/d/e/2PACX-1vTGlb33QLg_uIJ1a_abJKemS1_clBrsH5k8VNl7w-X2ywdjafvFzxV57BWEIIlg_0rBeafZyyRtCi-K/pub?start=false&loop=false&delayms=3000)

---

## Notebooks

All 8 notebooks run in **Google Colab** or locally using the root `uv` environment (`bmed365-2027` kernel in JupyterLab, VS Code, Cursor, or **Google Antigravity**; see the main [README](../README.md)).

### Main & Extended Notebooks

Start with the three **Core** notebooks (`00`–`02`), then pick **at least one** **Recommended** clinical application notebook (`03` IBS or `04` WAIS-IV). Treat `02b` as an **Optional** deep dive into mixed data types and Gower distance.

| Priority | Est. Time | Notebook | Description | Colab |
|:--------:|:---------:|:---------|:------------|:-----:|
| **Core** | ~25 min | [00-introduction.ipynb](./notebooks/00-introduction.ipynb) | **Introduction to graph theory, network science, and PSN** – Basic concepts, Königsberg bridges proof, binary/weighted adjacency matrices, centrality, and interactive widget module | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/00-introduction.ipynb) |
| **Core** | ~30–35 min | [01-networkx_tutorial.ipynb](./notebooks/01-networkx_tutorial.ipynb) | **NetworkX tutorial** – Practical guide to `Graph`/`DiGraph`, attributes, stochastic generators (ER, WS, BA), centrality, layouts, geographic hospital flows, MNI brain connectomes, and GML I/O | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/01-networkx_tutorial.ipynb) |
| **Core** | ~30–35 min | [02-patient_similarity_network_iris.ipynb](./notebooks/02-patient_similarity_network_iris.ipynb) | **PSN with Iris benchmark** – Build your first similarity network: Euclidean distance, inverse similarity, adjacency heatmap, density/clustering/separation ratio, Louvain community detection, ARI/purity, and 10 exercises | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/02-patient_similarity_network_iris.ipynb) |
| Recommended | ~35–45 min | [03-patient_similarity_network_ibs_brain_cognition.ipynb](./notebooks/03-patient_similarity_network_ibs_brain_cognition.ipynb) | **PSN with real clinical data (IBS)** – Brain morphometry (FreeSurfer) & cognition (RBANS) across $n=78$ participants ([Lundervold et al., 2025](https://doi.org/10.3390/diagnostics15040470); [2026](https://doi.org/10.3390/diagnostics16020357)), honest null-result reporting, BH-FDR, multimodal late fusion (`P08`), and *Your Turn!* exercises | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/03-patient_similarity_network_ibs_brain_cognition.ipynb) |
| Recommended | ~35–45 min | [04-patient_similarity_network_IQ.ipynb](./notebooks/04-patient_similarity_network_IQ.ipynb) | **PSN with simulated WAIS-IV cognitive profiles** – Multi-level PSNs (10 subtests → 4 indices → 2 composites), polar radar profiles (*same FSIQ ≠ same profile*), NNF guidelines, and brief *HI vs. AI* preview | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/04-patient_similarity_network_IQ.ipynb) |
| Optional | ~25 min | [02b-patient_similarity_network_iris_extended.ipynb](./notebooks/02b-patient_similarity_network_iris_extended.ipynb) | **Extended mixed-data Iris PSN (Gower distance)** – Vectorized Gower distance with missing-value support across continuous, categorical, ordinal, and binary variables; feature weighting; Simple Matching vs. Jaccard | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/02b-patient_similarity_network_iris_extended.ipynb) |

### Solution Notebooks

*Practice **Productive Friction** — try predicting outputs and writing your own solution first before opening these notebooks!*

| Notebook | Description | Colab |
|:---------|:------------|:-----:|
| [02a-patient_similarity_network_iris_solutions.ipynb](./notebooks/02a-patient_similarity_network_iris_solutions.ipynb) | Worked solutions for all 10 exercises in Notebook `02` (Gaussian RBF kernel, sparsification, clinical PSN design, scaling, K-means, centrality, sub-networks, robustness, Manhattan vs. Euclidean, interactive slider) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/02a-patient_similarity_network_iris_solutions.ipynb) |
| [04a-patient_similarity_network_IQ_solutions.ipynb](./notebooks/04a-patient_similarity_network_IQ_solutions.ipynb) | Worked solutions for Tasks 1–5 in Notebook `04` ($k$-NN sensitivity, age-group PSNs, descriptive subtest variance with double-dipping caveat, NNF descriptors, Euclidean vs. Cosine, mixed-data Gower) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/notebooks/04a-patient_similarity_network_IQ_solutions.ipynb) |

---

## How Lab 1 Connects to the Rest of BMED365

- **← [Lab 0 (ML)](../Lab0-ML/README.md) & [Quick Start](../Lab-QuickStart/README.md):** Extends supervised row-wise classification ($y \approx f(\mathbf{X}; \theta)$) into unsupervised relational structure ($G = (V, E, W)$). **Module 5** of Quick Start consolidates NetworkX/PSN in the live Tue 12 Jan clinic.
- **→ [Lab 2 (Deep Learning)](../Lab2-DL) & [Lab 3 (GenAI & LLMs)](../Lab3-GenAI-LLM):** Cosine similarity (`04a` Task 5a) is the same mathematical operation powering **RAG embedding retrieval** and **transformer attention** (a soft weighted graph over tokens), alongside **neurosymbolic knowledge graphs** and GNN intuition.
- **→ [Block 1 Team Project (Glioblastoma)](../Team-project/README.md):** Multimodal late fusion (`03` Section 3.7, `P08`) maps directly onto precision-oncology patient stratification combining mpMRI radiomics, clinical covariates, and *IDH*/*MGMT* biomarkers.
- **→ [Lab 4 (Computational Imaging)](../Lab4-Comp-Imag):** `01` previews MNI brain space and orientation conventions; graph topology returns in **IMC spatial cell-neighborhood networks** ([IMC-example](../Lab4-Comp-Imag/IMC-example/README.md)).
- **→ Week 8 (`AI vs HI`) & [Home Exam](../Exam/README.md):** `04` Section 5 previews our Week 8 closing reflections on human vs. artificial intelligence; `N01–N10` and `P01–P08` represent 18 of 154 catalog topics.

---

## AI-Assisted Learning

Example prompts to explore in *Centaur/Cyborg* mode (e.g., via UiB-internal **https://chat.uib.no**, Gemini, ChatGPT, or Claude):
- _Why does `nx.betweenness_centrality(G, weight='weight')` give the wrong answer when edge weights represent patient **similarity**?_
- _Compare Euclidean distance, Cosine similarity, and Gower distance for a patient cohort with age, blood pressure, sex, and tumor stage._
- _Why are Kruskal–Wallis p-values computed on the same features used for Louvain clustering statistically invalid ("double-dipping")?_
- _Explain how multimodal late fusion ($S = \alpha S_{\text{MRI}} + (1-\alpha) S_{\text{cognition}}$) addresses a 36:6 feature-count imbalance._

---

## Key References & External Resources

### Selected PSN Literature
- **Pai, S., & Bader, G.D.** (2018). *Patient Similarity Networks for Precision Medicine*. *Journal of Molecular Biology*, 430(18 Pt A), 2924–2938. [DOI: 10.1016/j.jmb.2018.05.037](https://doi.org/10.1016/j.jmb.2018.05.037)
- **Wang, B., et al.** (2014). *Similarity network fusion for aggregating data types on a genomic scale*. *Nature Methods*, 11(3), 333–337. [DOI: 10.1038/nmeth.2810](https://doi.org/10.1038/nmeth.2810)
- **Lundervold, A., et al.** (2025). *Brain Morphometry and Cognitive Features in the Prediction of Irritable Bowel Syndrome*. *Diagnostics*, 15(4), 470. [DOI: 10.3390/diagnostics15040470](https://doi.org/10.3390/diagnostics15040470)
- **Lundervold, A., et al.** (2026). *Patient similarity networks for irritable bowel syndrome: Revisiting brain morphometry and cognitive features*. *Diagnostics*, 16(2), 357. [DOI: 10.3390/diagnostics16020357](https://doi.org/10.3390/diagnostics16020357)
- **Gower, J.C.** (1971). *A General Coefficient of Similarity and Some of Its Properties*. *Biometrics*, 27(4), 857–871.

### Graph Theory and Network Science
- **Barabási, A.-L.** (2016). *Network Science*. Cambridge University Press. [Free online](http://networksciencebook.com/)
- **Khan Academy Graph Theory:** [Describing graphs](https://www.khanacademy.org/computing/computer-science/algorithms/graph-representation/a/describing-graphs)
- **Graph Theory Tutorials by Sarada Herke:** [YouTube playlist](https://www.youtube.com/playlist?list=PLoJC20gNfC2gmT_5WgwYwGMvgCjYVsIQg)
- **Introduction to Graph Theory for Medical Students:** [Notes](https://docs.google.com/document/d/1Hy68-fjs1EJV3LL03qYusYydyXP7IAwsUnIYlaC9MdE/edit?usp=sharing) (Deep Research overview)

### Jupyter Notebook
- [Jupyter Notebook Beginner Guide](https://jupyter-notebook-beginner-guide.readthedocs.io/en/latest/index.html)
- [DataCamp Tutorial on Jupyter Notebook](https://www.datacamp.com/tutorial/tutorial-jupyter-notebook)
