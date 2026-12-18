# Team Project &nbsp;&nbsp;&nbsp; <span style="font-size: 16px;">[BMED365]</span>
## _Precision Medicine and Quantitative Imaging in Glioblastoma_

> **Note:** The **project report should be written in English** (see the [LaTeX template](./latex-template/)).

---

## Team Organization

Students are organized into **interdisciplinary teams** with a balanced mix of backgrounds. The team composition will be announced at the start of the course.

This interdisciplinary composition reflects real-world research teams where medical expertise meets computational and technical skills.

### Target Audience

- **BMED365**: Master students in biomedicine, including specializations in bioinformatics, medical physics, molecular biology, medical technology, and related fields. Some students have recently completed their BSc.

The project is designed to accommodate this diversity of backgrounds while encouraging collaboration and mutual learning.

---



## Team Project Presentation *(Compulsory On-Campus Controlling Element)*

**Tuesday 26.01.2027, 08:15–10:00, Aud 4** (20 min per team, **physical on-campus attendance and active oral participation + live Q&A by all team members**)

> **Compulsory requirement & registration:** Physical attendance and active individual oral contribution during the group presentation and Q&A—together with submission of the team report PDF (including the mandatory AI Provenance Declaration)—are **individually verified and registered (`Approved / Not approved`) by the course coordinator** as one of BMED365's two supervised on-campus controlling elements required before sitting the final Inspera home exam (Fri 5 Mar 2027).

## Team Project Report Submission

**Deadline: Thursday 28.01.2027, 16:00** – One member submits the team report (as a PDF file, including the mandatory AI Provenance Declaration) to Mitt-UiB on behalf of the team.

---

## Learning Objectives

Upon completion of this project, students should be able to:

- **Describe** relevant imaging technologies and modalities used in glioblastoma diagnosis and monitoring
- **Identify** appropriate machine learning approaches for medical image segmentation and classification tasks
- **Integrate** knowledge from different fields (imaging, computation, clinical medicine) into a coherent research proposal
- **Recognize** key ethical considerations in AI-based medical imaging, including patient privacy, data protection, and fairness
- **Outline** a basic data management plan following FAIR principles
- **Collaborate** effectively in an interdisciplinary team to produce a joint written document

---

## Project Motivation

### Why a Grant Proposal Rather Than Data Analysis?

This project asks you to write a research plan (grant proposal sketch) rather than perform actual data analysis. This design is pedagogically motivated:

1. **Conceptual understanding**: Writing a research plan requires you to demonstrate understanding of the field without getting lost in technical debugging or implementation details.

2. **Real-world practice**: Researchers spend considerable time crafting proposals before any data collection. This mirrors authentic academic practice.

3. **Integrative thinking**: You must bring together knowledge across imaging, machine learning, ethics, and clinical domains, which is the kind of integrative thinking essential for translational research.

4. **Collaborative writing**: Group collaboration on a written document is more manageable than coordinating code across different skill levels and computational environments.

5. **Leveling the playing field**: Students with different technical backgrounds can contribute meaningfully. Medical students bring clinical insight; biomedical/technical students bring methodological knowledge.

### Why Glioblastoma?

Glioblastoma (*IDH*-wildtype, CNS WHO grade 4) represents an ideal case study for precision medicine and quantitative imaging:

- **Clinical urgency**: Median overall survival remains ~14–16 months despite maximal safe resection, radiotherapy, and temozolomide, creating a pressing need for earlier response assessment and individualized therapy
- **Molecular precision**: Under **WHO CNS5 (2021)** and **cIMPACT-NOW Updates 9 & 11 (2025–2026)**, diagnosis and stratification integrate histology with molecular biomarkers (*IDH*-wildtype status, *TERT* promoter mutation, *EGFR* amplification, +7/−10, *MGMT* promoter methylation, and genome-wide DNA methylation profiling)
- **Multimodal & longitudinal imaging**: Clinical workflows span pre- and post-treatment multiparametric MRI (T1, T1+Gd, T2, FLAIR, diffusion, perfusion) and amino acid PET (**RANO 2.0**, **RANO resect**, **PET RANO 1.0**), raising challenging real-world problems such as distinguishing true progression from pseudoprogression
- **Multiscale frontiers**: Active breakthroughs link macro-scale MRI/PET to micro-scale intraoperative optical/digital pathology (e.g., **FastGlioma**, **BraTS-Path**), 3D spatial omics, brain MRI foundation models (**BrainIAC**, **MedSAM2**), and physics-informed tumor digital twins (**GliODIL**)
- **Open benchmarks & community**: Annual **BraTS** challenges (including post-treatment glioma, pathology, and Sub-Saharan Africa cohorts) and curated open datasets (**UCSF-PDGM**, **UPenn-GBM**, **MU-Glioma-Post**, **LUMIERE**) support transparent, reproducible research

---

## Project Description

Imagine that you are part of a group of established, successful researchers who will collaborate on an important biomedical and medical challenge. An open call for research projects has been announced under a new umbrella program titled **"Artificial Intelligence and Computational (Bio)medicine"**. Your interdisciplinary group is aiming for a project on **"Precision Medicine and Quantitative Imaging in Glioblastoma: A Multiscale Approach"**.

> 📌 **Please note:** The task is to **write a research plan** (a grant proposal sketch) for a hypothetical project, **not** to actually conduct the project with data analysis or coding. You should describe *what* you would do, *how* and *why*, but not perform the actual analysis.

### Focus Areas

Teams do not need to cover every topic below; choose a coherent, realistic combination that fits your proposed aims:

1. **Multiscale imaging & clinical standards**: Macro-scale pre- and post-treatment mpMRI (structural, diffusion, perfusion) and amino acid PET (**RANO 2.0**, **RANO resect**, **PET RANO 1.0**); micro-scale digital histopathology or stimulated Raman histology (**FastGlioma**, **BraTS-Path**); and molecular profiling (WHO CNS5 biomarkers, DNA methylation, 3D spatial omics)
2. **Quantitative imaging biomarkers & longitudinal tracking**: Volumetric resection and response assessment, tumor habitat imaging, differentiating progression from pseudoprogression, and realistic radiogenomics (accounting for external-validation pitfalls such as MRI-only *MGMT* prediction)
3. **Modern AI & computational paradigms**: Rigorous 3D segmentation baselines (**nnU-Net v2**, **MONAI** / **fastMONAI**), neuroimaging and pathology **foundation models** (**BrainIAC**, **BrainSegFounder**, **MedSAM2**, **VISTA3D**, **UNI**/**CHIEF**), **federated learning** (**FeTS**), **neurosymbolic AI** encoding WHO CNS5 rules, and **physics-informed digital twins** (**GliODIL**) for individualized radiotherapy planning
4. **Graph theory, patient similarity networks (PSN) & graph ML** for discovering patient subgroups, multimodal fusion, and supporting precision medicine *(optional alternative or complementary approach)*
5. **Rigorous evaluation & clinical translation**: Beyond Dice alone — boundary metrics (HD95, NSD) guided by **Metrics Reloaded (2024)**, uncertainty/calibration, multi-center and global-equity validation (**BraTS-Africa**), and reporting standards (**CLAIM 2024**, **TRIPOD+AI**, **FUTURE-AI**)
6. **Ethics, data governance & FAIR**: Patient privacy (GDPR, pseudonymization vs. anonymization), algorithmic fairness/bias, **EU AI Act (2024/1689)** + **Digital Omnibus (2026/1744)**, **European Health Data Space (EHDS, 2025/327)**, and FAIR data/model sharing

---

## Report Organization

### Research Plan
**(3 to 5 pages including figures and reference list)**

| Section | Content | Questions to Consider |
|---------|---------|----------------------|
| **Background** | Brief introduction to the field | What is the clinical problem? What are current approaches? |
| **Objectives** | Aims and expected outcomes | What do you want to achieve? Why is it relevant? |
| **Materials** | Data sources, patient cohorts | Which datasets would you use? What kind of images? |
| **Methods** | Imaging analysis, ML approaches | How would you process images? Which methods would you apply? |
| **Evaluation** | How to assess results | How would you know if your approach works? |

#### Guidance on Methods and Evaluation

Your methods section should describe (at a conceptual level):

- **Preprocessing & harmonization**: What needs to happen to images before analysis? (e.g., co-registration across MRI sequences, skull-stripping/defacing, intensity normalization, handling missing MRI sequences or post-surgical resection cavities, and scanner/site harmonization). You do not need exact software commands, but should understand why preprocessing matters.

- **Modeling approach**: What type of method would you use and why? (e.g., a self-configuring 3D CNN like **nnU-Net**, a fine-tuned neuroimaging/pathology foundation model like **BrainIAC** or **MedSAM2**, a **federated learning** setup across hospitals, a **neurosymbolic** WHO CNS5 knowledge graph, a **physics-informed tumor growth model**, or a **Patient Similarity Network**). Explain clearly why the approach fits your clinical question.

- **Training, validation & domain shift**: Where would training data come from, and how would you prevent data leakage (always split at the *patient* level, never by 2D slices)? How would you verify generalization on external hospitals, longitudinal post-treatment scans, or underrepresented populations (e.g., **BraTS-Africa**)?

- **Performance metrics & reporting standards**: How would you measure clinical usefulness? Following **Metrics Reloaded (2024)**, combine overlap metrics (Dice similarity coefficient) with boundary distance metrics (e.g., 95th-percentile Hausdorff distance, HD95) for segmentation — especially for small post-treatment lesions — and pair discrimination (AUROC/PR-AUC) with **calibration** and **uncertainty quantification** for classification/prognosis. Note alignment with **CLAIM 2024**, **TRIPOD+AI**, or **FUTURE-AI**.

> **Note for students**: You are not expected to implement these methods or know all technical details. The goal is to show that you understand the general workflow, trade-offs, and validation pitfalls, and can describe them clearly. Use the literature and resources provided to learn about current approaches.

### Data Management Plan and Ethical Considerations
**(1.5 to 2.5 pages including graphics or links)**

| Section | Content |
|---------|---------|
| **Data description** | Types of data you would use (pre-/post-op mpMRI, PET, pathology, genomics), formats (DICOM, NIfTI, BIDS), approximate volume |
| **Data and code sharing** | Where and under what access controls/licenses you would store and share data, code, and model weights |
| **FAIR principles** | How you would make data, metadata, and models Findable, Accessible, Interoperable, and Reusable |
| **Ethical & regulatory considerations** | Patient consent, GDPR (pseudonymization vs. anonymization), bias/fairness, EU AI Act & EHDS awareness |

#### Key Ethical Considerations for AI in Medical Imaging

Your ethics section should address:

- **Patient consent, privacy & de-identification**: How is patient data protected? Remember that under GDPR, **pseudonymized data is still personal data**, and 3D head MRI requires defacing/skull-stripping to prevent facial re-identification.
- **Data protection & AI regulations**: Awareness of **GDPR** (including research legal basis and Norwegian REK approval), the **EU AI Act (Regulation (EU) 2024/1689 + Digital Omnibus 2026/1744)** classifying diagnostic medical AI as *high-risk* alongside MDR/IVDR, and the **European Health Data Space (EHDS, Regulation (EU) 2025/327)** governing secure secondary research access to health imaging data.
- **Fairness, global equity & shortcut bias**: Could the AI system perform worse across scanners, hospitals, age/sex groups, or underrepresented regions (e.g., low-field MRI in Sub-Saharan Africa), or exploit unintended demographic/site shortcuts?
- **Transparency, uncertainty & human oversight**: Can clinicians interpret model outputs, recognize high-uncertainty cases, and guard against automation bias in human-in-the-loop workflows?

> **Note**: You do not need to be a legal expert. The goal is to demonstrate awareness of these issues and show that you have thought about them in the context of your proposed project.

---

## Assessment Criteria

| Component | Weight | What We Look For |
|-----------|--------|------------------|
| **Background and Objectives** | 20% | Clear description of the problem, well-defined aims, understanding of clinical relevance |
| **Materials and Methods** | 30% | Appropriate choice of data and methods, logical workflow, demonstration of understanding |
| **Relevance and Impact** | 20% | Why this project matters, potential benefits, realistic scope |
| **Ethics and Data Management** | 20% | Awareness of privacy and ethical issues, basic data management plan, FAIR principles |
| **Writing Quality** | 10% | Clear structure, appropriate use of references, readable figures, good language |

> **Note**: We do not expect you to propose something completely novel or to have deep technical expertise. We are looking for evidence that you understand the field, can describe a reasonable approach, and have thought carefully about the ethical dimensions.

---

## Preparation Guide

### Familiarize yourself with LaTeX and the report template

We use the online, collaborative LaTeX editor [Overleaf](https://www.overleaf.com) for writing the report.

**LaTeX resources:**
- [What is LaTeX?](https://en.wikipedia.org/wiki/LaTeX)
- [Why use LaTeX for scientific writing?](https://mildopinions.wordpress.com/2008/07/07/why-i-use-latex-in-biology)
- [LaTeX best practices](https://www.tug.org/pracjourn/2007-4/senthil/senthil.pdf)
- [Academic journal templates](https://www.overleaf.com/latex/templates/tagged/academic-journal)

**Project template:**
- LaTeX source: [[BMED365_2027_project_team_k.tex](./latex-template/BMED365_2027_project_team_k.tex)]
- Example figure: [[bmed365_dummy_fig.png](./latex-template/bmed365_dummy_fig.png)]
- Compiled PDF: [[BMED365_2027_project_team_k.pdf](./latex-template/BMED365_2027_project_team_k.pdf)]

**Example of expected detail level:**
- Seili Summer School 2019 project report (Prostate Cancer theme):
  - Overleaf project: [[view](https://www.overleaf.com/read/xwjxwcnpzhqv)]
  - Source files: [[main.tex](./latex-template/Seili_2020_example/main.tex)], [[Fig1](./latex-template/Seili_2020_example/Fig1_The_process_of_autoEncoder.png)], [[Fig2](./latex-template/Seili_2020_example/Fig2_Overview_of_the_process.png)]
  - Compiled PDF: [[Seili_2020_project_template.pdf](./latex-template/Seili_2020_example/Seili_2020_project_template.pdf)]

### Key BMED365-2027 Course Links for This Project

- **[BMED365-2027 Hands-On Course Companion (PDF)](../Course-description-topics/bmed365-2027-hands-on-companion.pdf)** — Sections 3 (PSN & multimodal fusion), 4 (3D BraTS mpMRI segmentation), and 6 (XAI, TRIPOD+AI, FAIR, and EU AI Act governance) directly mirror this proposal's structure.
- **[Lab 1: Network Science & Patient Similarity Networks](../Lab1-NetworkSci-PSN/README.md)** — Graph-based patient stratification and multimodal similarity network fusion.
- **[Lab 3 Notebook 08: Neurosymbolic AI & WHO 2021 CNS Tumors](../Lab3-GenAI-LLM/notebooks/08-neurosymbolic-ai.ipynb)** — Demonstrates how WHO CNS5 glioma diagnostic rules (*IDH*, *MGMT*, 1p/19q, *TERT*, *EGFR*, +7/−10) can be combined with neural imaging models as an auditable knowledge graph.
- **[Lab 3: XAI, Ethics & Trustworthy AI](../Lab3-GenAI-LLM/README.md)** (`05-xai-explainable-ai.ipynb`, `06-ai-ethics-medicine.ipynb`, `07-trustworthy-ai.ipynb`, plus [grant writing prompt templates](../Lab3-GenAI-LLM/prompts/grant_writing.txt)).
- **[Lab 4: mpMRI Glioma Segmentation](../Lab4-Comp-Imag/mpMRI-glioma/README.md)** — Hands-on 3D U-Net / MONAI / `fastMONAI` workflow on BraTS-derived multiparametric MRI with `WT / TC / ET` evaluation.
- **[Lab 5: Computational Modeling](../Lab5-Comp-Mod/README.md)** — Mechanistic ODE/PDE modeling concepts that bridge directly to physics-informed glioblastoma digital twins.

---

## Information Sources

### Background Knowledge

#### Brain Biology and Pathology
- Coursera: [Medical Neuroscience](https://www.coursera.org/learn/neurobiology), especially the lecture on [brain tumors](https://www.coursera.org/lecture/neurobiology/brain-tumors-fUcn4)
- The Human Protein Atlas: [Brain Atlas](https://www.proteinatlas.org/humanproteome/brain)

#### WHO CNS5 Classification, cIMPACT-NOW & Clinical Standards (2021–2026)

> **Important:** Under **WHO CNS5 (2021)**, the diagnosis *"Glioblastoma, IDH-wildtype"* (CNS WHO grade 4) requires molecular confirmation of *IDH*-wildtype status (with histological necrosis/microvascular proliferation, or molecular criteria: *TERT* promoter mutation, *EGFR* amplification, or +7/−10 copy-number changes). Recent **cIMPACT-NOW Updates 9 & 11 (2025–2026)** further formalize genome-wide DNA methylation profiling and refine molecular-GBM criteria (e.g., cautioning against diagnosing glioblastoma solely on an isolated *TERT* mutation in histologically low-grade tumors or in patients under 40). Meanwhile, **RANO 2.0 (2023)**, **RANO resect (2023)**, and **PET RANO 1.0 (2024)** define modern quantitative imaging endpoints.

- Louis DN et al. **The 2021 WHO Classification of Tumors of the Central Nervous System: a summary.** *Neuro-Oncology* 2021;23(8):1231–1251. [[DOI](https://doi.org/10.1093/neuonc/noab106)]

- Aldape K et al. **cIMPACT-NOW update 9: Recommendations on utilization of genome-wide DNA methylation profiling for central nervous system tumor diagnostics.** *Neuro-Oncology Advances* 2025;7(1):vdae228. [[DOI](https://doi.org/10.1093/noajnl/vdae228)]

- Wesseling P et al. **cIMPACT-NOW update 11: Proposal on adaptation of diagnostic criteria for *IDH*- and *H3*-wildtype diffuse high-grade gliomas and for posterior fossa ependymal tumors.** *Brain Pathology* 2026;36(1):e70035. [[DOI](https://doi.org/10.1111/bpa.70035)]

- Wen PY et al. **RANO 2.0: Update to the Response Assessment in Neuro-Oncology Criteria for High- and Low-Grade Gliomas in Adults.** *Journal of Clinical Oncology* 2023;41(29):5187–5199. [[DOI](https://doi.org/10.1200/JCO.23.01059)]
  - *Unified response criteria adopting the post-radiotherapy MRI as baseline for newly diagnosed GBM, addressing pseudoprogression, and supporting volumetric 3D assessment.*

- Karschnia P et al. **Prognostic validation and refinement of a classification system for extent of resection in glioblastoma: A report of the RANO resect group.** *Neuro-Oncology* 2023;25(5):940–954. [[DOI](https://doi.org/10.1093/neuonc/noac193)]
  - *Establishes quantitative volumetric categories for extent of resection, demonstrating survival benefit of supramaximal resection beyond contrast-enhancing margins.*

- Albert NL et al. **PET-based response assessment criteria for diffuse gliomas (PET RANO 1.0): a report of the RANO group.** *The Lancet Oncology* 2024;25(1):e29–e41. [[DOI](https://doi.org/10.1016/S1470-2045(23)00525-9)]
  - *Standardizes amino acid PET (FET, FDOPA, MET) for evaluating diffuse glioma response and resolving MRI ambiguity between true progression and treatment effects.*

- Mellinghoff IK et al. **Vorasidenib in *IDH1*- or *IDH2*-Mutant Low-Grade Glioma (INDIGO).** *New England Journal of Medicine* 2023;389(7):589–601. [[DOI](https://doi.org/10.1056/NEJMoa2304194)]
  - *Landmark targeted therapy trial (FDA-approved 2024, EMA 2025) illustrating why separating IDH-wildtype glioblastoma from IDH-mutant glioma under WHO CNS5 is directly actionable.*

- Aldape K et al. **Challenges to curing primary brain tumours.** *Nature Reviews Clinical Oncology* 2019;16:509–520. [[DOI](https://doi.org/10.1038/s41571-019-0177-5)]

---

### Brain Tumors, Neuroimaging & Benchmarks

#### State-of-the-Art Review Articles & Validation Standards (2024–2025)

- Dorfner FJ, Patel JB, Kalpathy-Cramer J, Gerstner ER, Bridge CP. **A review of deep learning for brain tumor analysis in MRI.** *npj Precision Oncology* 2025;9:2. [[DOI](https://doi.org/10.1038/s41698-024-00789-2)]
  - *Broad 2025 clinical-translational review spanning segmentation, quantitative response tracking, molecular classification, and survival prediction.*

- Ghadimi DJ et al. **Deep Learning-Based Techniques in Glioma Brain Tumor Segmentation Using Multi-Parametric MRI: A Review on Clinical Applications and Future Outlooks.** *Journal of Magnetic Resonance Imaging* 2025;61(3):1094–1109. [[DOI](https://doi.org/10.1002/jmri.29543)]
  - *Comprehensive review covering CNNs, attention mechanisms, transformers, and clinical translation bottlenecks in mpMRI glioma segmentation.*

- Maier-Hein L et al. **Metrics reloaded: recommendations for image analysis validation.** *Nature Methods* 2024;21(2):195–212. [[DOI](https://doi.org/10.1038/s41592-023-02151-z)]
  - *International consensus guide on choosing validation metrics (e.g., why Dice alone is insufficient and should be paired with boundary/distance metrics like HD95 or NSD).*

- Isensee F et al. **nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation.** *Nature Methods* 2021;18(2):203–211. [[DOI](https://doi.org/10.1038/s41592-020-01008-z)] & Isensee F et al. **nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.** *MICCAI 2024*. [[DOI](https://doi.org/10.1007/978-3-031-72114-4_47)] [[arXiv](https://arxiv.org/abs/2404.09556)]
  - *Demonstrates that well-configured 3D CNNs remain top performers when benchmarked fairly against modern Transformer and Mamba architectures.*

#### BraTS Challenge Ecosystem (2024–2026)

The **BraTS (Brain Tumor Segmentation) Challenge**, hosted on Synapse in partnership with MICCAI, RSNA, ASNR, and RANO, has evolved far beyond preoperative glioma segmentation. The **2024–2026 BraTS series** (including the **BraTS 2025 Lighthouse Challenge** and **BraTS 2026**) spans clinically realistic, multiscale, and globally diverse tasks:

- **BraTS Challenge Portal**: [[synapse.org/brats](https://www.synapse.org/brats)]
  - Key tasks: **Post-Treatment Adult Glioma (GLI-POST)** (introducing resection cavity labeling), **BraTS-Path** (histopathologic WSI sub-region classification), **BraTS-Africa / SSA** (Sub-Saharan Africa global equity), **Missing-Modality Synthesis & Inpainting**, Meningioma (MEN), Brain Metastases (MET), and Pediatric Tumors (PED).

- Menze BH et al. **The Multimodal Brain Tumor Image Segmentation Benchmark (BRATS).** *IEEE Trans Med Imaging* 2015;34(10):1993–2024. [[DOI](https://doi.org/10.1109/TMI.2014.2377694)] *(foundational benchmark)*

- Correia de Verdier M et al. **The 2024 Brain Tumor Segmentation (BraTS) Challenge: Glioma Segmentation on Post-treatment MRI.** *arXiv* 2024. [[arXiv:2405.18368](https://arxiv.org/abs/2405.18368)]
  - *Shifts BraTS into longitudinal post-treatment clinical care, adding the resection cavity (RC) as a dedicated segmented compartment.*

- Adewole M et al. **The Brain Tumor Segmentation (BraTS) Challenge 2023: Glioma Segmentation in Sub-Saharan Africa Patient Population (BraTS-Africa).** *arXiv* 2023 [[arXiv:2305.19369](https://arxiv.org/abs/2305.19369)] & dataset descriptor in *Radiology: Artificial Intelligence* [[DOI](https://doi.org/10.1148/ryai.240528)]
  - *Addresses demographic and scanner domain shift across underrepresented clinical populations.*

- Bakas S et al. **BraTS-Path Challenge: Assessing Heterogeneous Histopathologic Brain Tumor Sub-regions.** *arXiv* 2024. [[arXiv:2405.10871](https://arxiv.org/abs/2405.10871)]
  - *Extends BraTS from macro-scale MRI to micro-scale digital histopathology of glioblastoma tissue heterogeneity.*

- Kofler F et al. **BraTS Orchestrator: Democratizing and Disseminating State-of-the-Art Brain Tumor Image Analysis.** *arXiv* 2025. [[arXiv:2506.13807](https://arxiv.org/abs/2506.13807)] [[GitHub](https://github.com/BrainLesion/BraTS)]

---

### Artificial Intelligence, Multiscale Precision Medicine & Digital Twins

#### Foundational Neuro-Oncology AI Articles

- Lundervold AS, Lundervold A. **An overview of deep learning in medical imaging focusing on MRI.** *Zeitschrift für Medizinische Physik* 2019;29(2):102–127. [[DOI](https://doi.org/10.1016/j.zemedi.2018.11.002)]

- Rudie JD et al. **Emerging Applications of Artificial Intelligence in Neuro-Oncology.** *Radiology* 2019;290(3):607–618. [[DOI](https://doi.org/10.1148/radiol.2018181928)]

- Kickingereder P et al. **Automated quantitative tumour response assessment of MRI in neuro-oncology with artificial neural networks.** *The Lancet Oncology* 2019;20(5):728–740. [[DOI](https://doi.org/10.1016/S1470-2045(19)30098-1)]

- Acosta JN, Falcone GJ, Rajpurkar P, Topol EJ. **Multimodal biomedical AI.** *Nature Medicine* 2022;28(9):1773–1784. [[DOI](https://doi.org/10.1038/s41591-022-01981-2)]

#### Multiscale Imaging, Intraoperative AI & Spatial Heterogeneity (2023–2025)

- Kondepudi A, Pekmezci M, Hou X, ..., Hollon T et al. **Foundation models for fast, label-free detection of glioma infiltration (FastGlioma).** *Nature* 2025;637(8045):439–445. [[DOI](https://doi.org/10.1038/s41586-024-08169-3)]
  - *Visual foundation model on label-free stimulated Raman histology (SRH) that detects microscopic glioma infiltration within seconds during surgery, outperforming standard-of-care fluorescence and MRI guidance (succeeds Hollon et al., Nature Medicine 2020).*

- Vermeulen C et al. **Ultra-fast deep-learned CNS tumour classification during surgery (Sturgeon).** *Nature* 2023;622:842–849. [[DOI](https://doi.org/10.1038/s41586-023-06615-2)]
  - *Combines real-time nanopore DNA methylation sequencing with deep learning for intraoperative WHO CNS5 molecular subtyping within ~60–90 minutes.*

- Mathur R et al. **Glioblastoma evolution and heterogeneity from a 3D whole-tumor perspective.** *Cell* 2024;187(2):446–463.e16. [[DOI](https://doi.org/10.1016/j.cell.2023.12.013)]
  - *Maps multi-regional 3D spatial genomics directly onto preoperative MRI coordinates, bridging macro-scale neuroimaging and cellular tumor evolution.*

- Gagnon L et al. **Deep Learning Segmentation of Infiltrative and Enhancing Cellular Tumor at Pre- and Posttreatment Multishell Diffusion MRI of Glioblastoma.** *Radiology: Artificial Intelligence* 2024;6(5):e230489. [[DOI](https://doi.org/10.1148/ryai.230489)]
  - *Uses advanced multishell diffusion MRI to segment infiltrative cellular tumor beyond contrast enhancement and predict survival.*

#### Physics-Informed Digital Twins, Radiogenomics Reality Checks & Trustworthy AI (2022–2025)

- Balcerak M, Weidner J, Karnakov P, ..., Wiestler B, Menze B. **Individualizing glioma radiotherapy planning by optimization of a data and physics-informed discrete loss (GliODIL).** *Nature Communications* 2025;16:5982. [[DOI](https://doi.org/10.1038/s41467-025-60366-4)]
  - *Fuses mpMRI and amino acid PET with a biophysical reaction-diffusion tumor growth PDE to infer occult microscopic infiltration and personalize radiotherapy target volumes.*

- Saeed N, Ridzuan M, Alasmawi H, Sobirov I, Yaqub M. **MGMT promoter methylation status prediction using MRI scans? An extensive experimental evaluation of deep learning models.** *Medical Image Analysis* 2023;90:102989. [[DOI](https://doi.org/10.1016/j.media.2023.102989)]
  - *Critical scientific reality check following the RSNA-ASNR-MICCAI BraTS radiogenomics challenge: shows that MRI-only deep learning models for MGMT methylation frequently collapse to near-chance performance on external validation, underscoring why rigorous external testing and realistic scope matter.*

- Pati S et al. **Federated learning enables big data for rare cancer boundary detection.** *Nature Communications* 2022;13:7346. [[DOI](https://doi.org/10.1038/s41467-022-33407-5)]
  - *The FeTS (Federated Tumor Segmentation) initiative across 71 institutions enabling privacy-preserving multi-site glioblastoma training without centralizing patient scans.*

- Kabir T et al. **A Bayesian deep segmentation framework for glioblastoma tumor segmentation using follow-up MRIs.** *Frontiers in Neuroimaging* 2025;4:1630245. [[DOI](https://doi.org/10.3389/fnimg.2025.1630245)]
  - *Incorporates epistemic uncertainty estimation into longitudinal post-treatment glioblastoma segmentation for safer clinical decision support.*

- Lu NH, Huang YH, Liu KY, Chen TB. **Deep learning-driven brain tumor classification and segmentation using non-contrast MRI.** *Scientific Reports* 2025;15:27831. [[DOI](https://doi.org/10.1038/s41598-025-13591-2)]
  - *Explores gadolinium-free segmentation and classification from non-contrast MRI—important when contrast agents are contraindicated or sequences are missing.*

- Prenosil GA et al. **Neuro-symbolic AI for auditable cognitive information extraction from medical reports.** *Communications Medicine* 2025;5(1):491. [[DOI](https://doi.org/10.1038/s43856-025-01194-x)]
  - *Illustrates auditable neurosymbolic clinical reasoning—directly complementary to BMED365 Lab 3 Notebook 08 (WHO CNS5 glioma knowledge graph).*

---

### Foundation Models for Neuroimaging & Computational Pathology

A major shift in 2024–2026 biomedical AI is the rise of **foundation models**—large models pretrained via self-supervised learning on tens of thousands of 3D brain scans or millions of histopathology tiles and then adapted to specific clinical tasks:

#### Brain MRI & 3D Medical Segmentation Foundation Models

- Tak D, Garomsa BA, Zapaishchykova A et al. **A generalizable foundation model for analysis of human brain MRI (BrainIAC).** *Nature Neuroscience* 2026;29(4):945–956. [[DOI](https://doi.org/10.1038/s41593-026-02202-6)] [[GitHub](https://github.com/AIM-KannLab/BrainIAC)]
  - *General-purpose 3D structural brain MRI foundation model evaluated across neuro-oncology tasks including glioma segmentation, IDH mutation prediction, and survival prognostication.*

- Cox J et al. **BrainSegFounder: Towards 3D Foundation Models for Neuroimage Segmentation.** *Medical Image Analysis* 2024;97:103301. [[DOI](https://doi.org/10.1016/j.media.2024.103301)]
  - *Self-supervised 3D brain MRI foundation model showing strong data efficiency when fine-tuned on BraTS glioma segmentation.*

- Ma J et al. **Segment Anything in Medical Images (MedSAM).** *Nature Communications* 2024;15:654 [[DOI](https://doi.org/10.1038/s41467-024-44824-z)] & **MedSAM2: Segment Anything in 3D Medical Images and Videos.** *arXiv* 2025 [[arXiv:2504.03600](https://arxiv.org/abs/2504.03600)] [[GitHub](https://github.com/bowang-lab/MedSAM)]
  - *Promptable medical segmentation foundation models extending from 2D slices (MedSAM) to native 3D volumetric medical imaging (MedSAM2).*

- He Y et al. **VISTA3D: A Unified Segmentation Foundation Model for 3D Medical Imaging.** *CVPR* 2025, pp. 20863–20873. [[arXiv:2412.05191](https://arxiv.org/abs/2412.05191)] [[GitHub](https://github.com/Project-MONAI/VISTA)]
  - *MONAI's unified automatic and interactive 3D medical segmentation foundation model.*

- Nguyen E, Liu H, Ruan D. **Necessity and impact of specialization of large foundation model for medical segmentation tasks.** *Medical Physics* 2025. [[DOI](https://doi.org/10.1002/mp.17470)]
  - *Shows that generalist foundation models still typically require domain-specific fine-tuning and rigorous benchmarking against specialist baselines.*

#### Computational Pathology Foundation Models (Multiscale Bridge)

- Chen RJ et al. **Towards a general-purpose foundation model for computational pathology (UNI).** *Nature Medicine* 2024;30:850–862. [[DOI](https://doi.org/10.1038/s41591-024-02857-3)]

- Wang X et al. **A pathology foundation model for cancer diagnosis and prognosis prediction (CHIEF).** *Nature* 2024;634:970–978. [[DOI](https://doi.org/10.1038/s41586-024-07894-z)]
  - *Whole-slide histopathology foundation models enabling molecular biomarker prediction (including glioma subtyping) and multimodal fusion with MRI.*

> **For your research plan:** You can propose adapting a foundation model (e.g., `BrainIAC`, `MedSAM2`, or `UNI`), or choose a proven specialist baseline such as **nnU-Net** (which remains competitive or superior in many 3D benchmarks; see Isensee et al., 2024). Comparing a foundation model against an `nnU-Net` baseline on external data is also a strong, realistic research design!

---

### Graph Theory and Patient Similarity Networks

> **Note:** This is an *optional alternative or complementary* approach to deep learning methods. Teams may choose to incorporate network-based analysis alongside or instead of traditional ML approaches.

#### Concept and Motivation

Patient Similarity Networks (PSN) represent patients as nodes in a graph, with edges connecting patients who are similar based on clinical, imaging, or molecular features. This approach enables:
- **Patient stratification**: Discovering natural subgroups (e.g., glioblastoma subtypes with different prognosis)
- **Precision medicine**: Identifying similar patients to inform treatment decisions
- **Multimodal integration**: Combining imaging features, molecular markers, and clinical variables in a unified framework

#### Foundational Articles

- Pai S, Bader GD. **Patient Similarity Networks for Precision Medicine.** Journal of Molecular Biology 2018;430(18):2924-2938. [[link](https://www.sciencedirect.com/science/article/pii/S0022283618308489)]
  - *Comprehensive review of PSN methods, similarity metrics, and applications in precision medicine.*

- Ruan P et al. **Using Association Signal Annotations to Boost Similarity Network Fusion.** Bioinformatics 2019;35(19):3718-3726. [[link](https://academic.oup.com/bioinformatics/article/35/19/3718/5368011)]

- Wang B et al. **Similarity network fusion for aggregating data types on a genomic scale.** Nature Methods 2014;11:333-337. [[link](https://www.nature.com/articles/nmeth.2810)]
  - *Foundational method for combining multiple data types using patient similarity networks.*

- Valous NA et al. **Graph machine learning for integrated multi-omics analysis.** *British Journal of Cancer* 2024;131(2):205–211. [[DOI](https://doi.org/10.1038/s41416-024-02706-7)]
  - *Modern review of graph neural networks (GNNs) and patient similarity graphs for multimodal oncology integration.*

#### Applications in Neuro-Oncology and Clinical Research

- Lundervold A et al. **Brain Morphometry and Cognitive Features in the Prediction of Irritable Bowel Syndrome.** *Diagnostics* 2025;15(4):470. [[link](https://doi.org/10.3390/diagnostics15040470)]
- Lundervold A et al. **Patient Similarity Networks for Irritable Bowel Syndrome: Revisiting Brain Morphometry and Cognitive Features.** *Diagnostics* 2026;16(2):357. [[link](https://doi.org/10.3390/diagnostics16020357)]
  - *Examples of ML and PSN methodology applied to neuroimaging and cognitive data.*

- Research groups have applied PSN to:
  - Stratifying glioma patients based on radiomic features
  - Identifying molecular subtypes from multimodal data
  - Predicting treatment response in brain tumor cohorts

#### Course Resources

See [Lab 1: Network Science and Patient Similarity Networks](../Lab1-NetworkSci-PSN/) for practical examples including:
- Introduction to graph theory and network science
- Building PSN from clinical data
- Community detection for patient stratification

> **For your research plan:** You can propose a PSN-based approach for patient stratification, either as the main method or as a complementary analysis to deep learning segmentation. Consider how network-based analysis could help identify glioblastoma subtypes or predict outcomes based on multimodal patient similarity.

---

### Software and Tools

Even though you will not run code yourself, it is useful to know which tools exist so you can describe realistic methods in your research plan.

#### Deep Learning, Neuroimaging & Graph Frameworks

| Tool | Description | Link |
|------|-------------|------|
| **nnU-Net (v2)** | Self-configuring 3D segmentation framework; perennial gold-standard BraTS baseline | [[GitHub](https://github.com/MIC-DKFZ/nnUNet)] |
| **MONAI & VISTA3D** | PyTorch-based medical imaging framework with 3D foundation models | [[monai.io](https://monai.io/)] [[VISTA](https://github.com/Project-MONAI/VISTA)] |
| **fastMONAI** | Low-code 3D medical imaging library developed at UiB/HVL/MMIV (used in Lab 4) | [[fastmonai.no](https://fastmonai.no)] |
| **BrainLesion / BraTS Orchestrator** | Unified Python suite (`brats`) for running SOTA BraTS pre-/post-op & synthesis models | [[GitHub](https://github.com/BrainLesion/BraTS)] |
| **BrainIAC** | Generalizable 3D human brain MRI foundation model (Nature Neuroscience 2026) | [[GitHub](https://github.com/AIM-KannLab/BrainIAC)] |
| **MedSAM / MedSAM2** | Promptable 2D/3D foundation models for medical image segmentation | [[GitHub](https://github.com/bowang-lab/MedSAM)] |
| **NetworkX & PyTorch Geometric (PyG)** | Python libraries for Patient Similarity Networks, WHO CNS5 knowledge graphs, and GNNs | [[networkx.org](https://networkx.org/)] [[pyg.org](https://pyg.org/)] |
| **SNFtool** | R package for Similarity Network Fusion | [[CRAN](https://cran.r-project.org/package=SNFtool)] |

#### Community Benchmarks & Illustration

- **Synapse BraTS Challenges**: Official annual brain tumor benchmarks & leaderboards [[synapse.org/brats](https://www.synapse.org/brats)]
- **Grand Challenge**: Open platform for biomedical imaging challenges and containerized algorithms [[grand-challenge.org](https://grand-challenge.org/)]
- **Metrics Reloaded Explorer**: Interactive guide for selecting medical image validation metrics [[metrics-reloaded.dkfz.de](https://metrics-reloaded.dkfz.de/)]

![Brain Tumor Segmentation Illustration](https://raw.githubusercontent.com/ellisdg/3DUnetCNN/master/doc/viz/tumor_segmentation_illusatration.gif)

*Brain tumor segmentation illustration (from the 3DUnetCNN BraTS tutorial)*

---

### Data Collections

> **WHO CNS5 Cohort Note:** Legacy cohorts such as **TCGA-GBM** were curated prior to WHO CNS5 (2021) and contain mixed *IDH* genotypes; pair or cross-validate them with modern WHO-CNS5-aligned and longitudinal post-treatment cohorts below.

| Dataset | Scope & Highlights | Link / DOI |
|---------|-------------------|------------|
| **BraTS 2024–2026** | Multi-center pre- & post-treatment adult glioma (with resection cavity), BraTS-Path, BraTS-Africa | [[synapse.org/brats](https://www.synapse.org/brats)] |
| **UPenn-GBM** | 630 de novo GBM patients: structural mpMRI, DSC perfusion, DTI, clinical, genomics & radiomics | [[TCIA](https://www.cancerimagingarchive.net/collection/upenn-gbm/)] [[DOI](https://doi.org/10.1038/s41597-022-01560-7)] |
| **UCSF-PDGM** | 501 diffuse glioma patients: mpMRI, ASL perfusion, DTI, expert segmentations & WHO CNS5 markers | [[TCIA](https://www.cancerimagingarchive.net/collection/ucsf-pdgm/)] [[DOI](https://doi.org/10.1148/ryai.220058)] |
| **MU-Glioma-Post** | 203 patients (~600 post-treatment longitudinal MRI timepoints), segmentations & clinical/molecular features | [[TCIA](https://www.cancerimagingarchive.net/collection/mu-glioma-post/)] [[DOI](https://doi.org/10.1038/s41597-025-06011-7)] |
| **LUMIERE** | Longitudinal GBM mpMRI with expert RANO response assessments, molecular status & survival | [[Figshare](https://doi.org/10.6084/m9.figshare.c.5904905)] [[DOI](https://doi.org/10.1038/s41597-022-01881-7)] |
| **RHUH-GBM** | Pre-operative, early post-operative & recurrence GBM mpMRI with expert segmentations | [[TCIA](https://www.cancerimagingarchive.net/collection/rhuh-gbm/)] [[DOI](https://doi.org/10.1016/j.dib.2023.109617)] |
| **BraTS-Africa (SSA)** | Sub-Saharan African glioma MRI cohort for global equity & domain-shift evaluation | [[TCIA DOI](https://doi.org/10.7937/v8h6-8x67)] [[DOI](https://doi.org/10.1148/ryai.240528)] |
| **TCGA-GBM** | Classic radiogenomics collection (pre-WHO CNS5; note mixed *IDH* status) | [[TCIA](https://www.cancerimagingarchive.net/collection/tcga-gbm/)] [[DOI](https://doi.org/10.7937/K9/TCIA.2016.RNYFUYE9)] |

**Key Dataset Descriptor References:**
- Bakas S et al. The University of Pennsylvania glioblastoma (UPenn-GBM) cohort: advanced MRI, clinical, genomics, & radiomics. *Scientific Data* 2022;9:453. [[DOI](https://doi.org/10.1038/s41597-022-01560-7)]
- Calabrese E et al. The University of California San Francisco Preoperative Diffuse Glioma MRI Dataset. *Radiology: Artificial Intelligence* 2022;4(6):e220058. [[DOI](https://doi.org/10.1148/ryai.220058)]
- Suter Y et al. The LUMIERE dataset: Longitudinal Glioblastoma MRI with expert RANO evaluation. *Scientific Data* 2022;9:768. [[DOI](https://doi.org/10.1038/s41597-022-01881-7)]
- Mahmoud E et al. MU-Glioma Post: A comprehensive dataset of automated MR multi-sequence segmentation and clinical features. *Scientific Data* 2025;12:1847. [[DOI](https://doi.org/10.1038/s41597-025-06011-7)]

---

### Ethics, Trustworthy AI & Regulatory Governance

#### Clinical Reporting & Trustworthy AI Standards (2024–2025)

- Tejani AS, Klontzas ME, Gatti AA et al. **Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 Update.** *Radiology: Artificial Intelligence* 2024;6(4):e240300. [[DOI](https://doi.org/10.1148/ryai.240300)]

- Collins GS, Moons KGM, Dhiman P et al. **TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods.** *BMJ* 2024;385:e078378. [[DOI](https://doi.org/10.1136/bmj-2023-078378)]

- Lekadir K, Frangi AF, Porras AR et al. **FUTURE-AI: international consensus guideline for trustworthy and deployable artificial intelligence in healthcare.** *BMJ* 2025;388:e081554. [[DOI](https://doi.org/10.1136/bmj-2024-081554)]

- Liu X et al. **Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: the CONSORT-AI extension.** *Nature Medicine* 2020;26:1364–1374. [[DOI](https://doi.org/10.1038/s41591-020-1034-x)]

#### Ethics, Fairness and Bias in Medical Imaging AI

- Vollmer S et al. **Machine learning and artificial intelligence research for patient benefit: 20 critical questions on transparency, replicability, ethics, and effectiveness.** *BMJ* 2020;368:l6927. [[DOI](https://doi.org/10.1136/bmj.l6927)]

- Morley J et al. **The ethics of AI in health care: A mapping review.** *Social Science & Medicine* 2020;260:113172. [[DOI](https://doi.org/10.1016/j.socscimed.2020.113172)]

- Gichoya JW et al. **AI recognition of patient race in medical imaging: a modelling study.** *The Lancet Digital Health* 2022;4(6):e406–e414. [[DOI](https://doi.org/10.1016/S2589-7500(22)00063-2)]
  - *Demonstrates that deep learning models can encode hidden demographic shortcuts from medical images, raising critical fairness risks.*

- Chen RJ et al. **Algorithmic fairness in artificial intelligence for medicine and healthcare.** *Nature Biomedical Engineering* 2023;7:719–742. [[DOI](https://doi.org/10.1038/s41551-023-01056-8)]

- Ueda D, Kakinuma T, Fujita S et al. **Fairness of artificial intelligence in healthcare: review and recommendations.** *Japanese Journal of Radiology* 2024;42:3–15. [[DOI](https://doi.org/10.1007/s11604-023-01474-3)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10764412/)]

- Koçak B, Ponsiglione A, Stanzione A et al. **Bias in artificial intelligence for medical imaging: fundamentals, detection, avoidance, mitigation, challenges, ethics, and prospects.** *Diagnostic and Interventional Radiology* 2025;31(2):75–88. [[DOI](https://doi.org/10.4274/dir.2024.242854)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11880872/)]

- Jha D, Durak G, Das A et al. **Ethical framework for responsible foundational models in medical imaging.** *Frontiers in Medicine* 2025;12:1544501. [[DOI](https://doi.org/10.3389/fmed.2025.1544501)] [[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12128638/)]

- Stanford Encyclopedia of Philosophy: **Ethics of Artificial Intelligence and Robotics** [[link](https://plato.stanford.edu/entries/ethics-ai)]

#### Regulatory Frameworks (EU, EEA/Norway & FDA)

- **EU AI Act — Regulation (EU) 2024/1689 + Digital Omnibus (2026/1744)**: Classifies diagnostic and prognostic medical imaging AI as *high-risk* (interfacing with MDR/IVDR; phased high-risk enforcement milestones: Annex III Dec 2027, Annex I medical devices Aug 2028; see Lab 3 slides for full timeline).
  - EU AI Act portal: [[digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)]
  - Aboy M, Minssen T, Vayena E. **Navigating the EU AI Act: Implications for regulated digital medical products.** *npj Digital Medicine* 2024;7:237. [[DOI](https://doi.org/10.1038/s41746-024-01232-3)]

- **European Health Data Space (EHDS) — Regulation (EU) 2025/327** *(entered into force March 2025)*: Establishes cross-border primary exchange (including medical imaging studies) and regulated **secondary use** of pseudonymized health data via Health Data Access Bodies (HDABs) for AI research and validation.
  - European Commission EHDS overview: [[health.ec.europa.eu](https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space-regulation-ehds_en)]

- **FDA AI-Enabled Medical Devices & Predetermined Change Control Plans (PCCP)**:
  - Singh R, Bapna M, Diab AR, Ruiz ES, Lotter W. **How AI is used in FDA-authorized medical devices: A taxonomy across 1,016 authorizations.** *npj Digital Medicine* 2025;8(1):388. [[DOI](https://doi.org/10.1038/s41746-025-01800-1)]

---

### Data Management Planning

#### FAIR Principles & Interoperability

Your data management plan should address how your project would ensure data, metadata, and models are:
- **F**indable: persistent identifiers (DOIs), rich clinical/imaging metadata
- **A**ccessible: clear governance and controlled-access protocols (GDPR / REK / EHDS HDABs)
- **I**nteroperable: standard medical imaging formats (**DICOM**, **NIfTI**, **BIDS**) and WHO CNS5 clinical ontologies
- **R**eusable: clear licenses, preprocessing/model provenance, and reproducible pipelines

**Resources:**
- Wilkinson MD et al. **The FAIR Guiding Principles for scientific data management and stewardship.** *Scientific Data* 2016;3:160018. [[DOI](https://doi.org/10.1038/sdata.2016.18)]
- FAIR Principles: [[go-fair.org](https://www.go-fair.org/fair-principles/)]
- Science Europe: Practical Guide to Research Data Management [[link](https://scienceeurope.org/our-resources/practical-guide-to-the-international-alignment-of-research-data-management/)]

#### Suggested Repositories

| Type | Repository | Use Case |
|------|------------|----------|
| Code | GitHub / GitLab | Version control, reproducible pipelines |
| Models | Zenodo, Hugging Face | Trained model weights & model cards with DOI |
| Data | TCIA, Synapse, Figshare | De-identified medical imaging data sharing |
| Preprints | arXiv, medRxiv, bioRxiv | Rapid dissemination |

---

### AI Tools, Provenance & Anti-Conjurer Policy

These tools may help with literature search, concept explanation, and language polish:

| Tool | Use Case | Link |
|------|----------|------|
| **UiB Chat (`chat.uib.no`)** | GDPR-safe, DPA-covered institutional AI chat for UiB students | [chat.uib.no](https://chat.uib.no) |
| **Claude** | Text analysis, academic writing, explaining concepts | [claude.ai](https://claude.ai) |
| **ChatGPT** | General AI assistant, brainstorming | [chatgpt.com](https://chatgpt.com) |
| **NotebookLM** | Source-grounded document analysis and synthesis | [notebooklm.google.com](https://notebooklm.google.com) |
| **Elicit** | AI-powered literature search | [elicit.com](https://elicit.com) |
| **Connected Papers** | Visualization of citation networks | [connectedpapers.com](https://www.connectedpapers.com) |
| **Semantic Scholar** | Academic search with citation context | [semanticscholar.org](https://www.semanticscholar.org) |

> **AI Use Policy (aligned with BMED365 Course Companion & Home Exam):** Search and AI tools are permitted **only as *Centaur/Cyborg* support** for your team's own reasoning, literature synthesis, and writing clarity — **not for end-to-end AI delegation (*Conjurer* mode)** of the grant proposal. Every citation, clinical claim, and methodological detail must be verified by the team against primary DOIs/sources.

#### Mandatory AI Provenance Declaration (Include in Report PDF)

Include a brief **AI Provenance & Tool Disclosure** paragraph at the end of your submitted PDF (does not count against the page limit) stating:
1. **Which search or AI tools** the team used (model/platform names),
2. **How they were used** (e.g., brainstorming, literature screening, LaTeX formatting, language editing — including representative prompts or supplied context/files where substantive),
3. **How the team verified** outputs and citations against primary sources, **or** an explicit statement confirming that **no AI tools were used**.

*Example template (adapt to your team's actual workflow):*
> **AI Provenance Declaration:** *During preparation of this proposal, our team used [Tool/Model(s)] in Centaur/Cyborg mode for [e.g., literature screening, LaTeX table formatting, and English language editing; representative prompts/context: ...]. All scientific design choices, clinical reasoning, and text were authored and reviewed by the team, and every reference was verified directly against its primary DOI.* (Or: *No AI tools were used in preparing this report.*)

---

## Team Checklist

Before you start, make sure everyone on the team has completed these tasks:

### Individual Preparation
- [ ] Created a free [Overleaf](https://www.overleaf.com) account (preferably using your Mitt-UiB Innloggings-ID)
- [ ] Accessed the LaTeX template and understood its structure
- [ ] Read at least one background article on glioblastoma and its quantitative imaging
- [ ] Familiarized themselves with WHO CNS5 (2021), cIMPACT-NOW updates, and RANO 2.0 / PET RANO 1.0
- [ ] Explored relevant open datasets (BraTS 2024–2026, UPenn-GBM, UCSF-PDGM, MU-Glioma-Post, LUMIERE)
- [ ] Looked at at least one modern framework (nnU-Net v2, MONAI / `fastMONAI`, BrainLesion/BraTS Orchestrator, BrainIAC, or MedSAM2)

### Team Organization
- [ ] Established a communication channel ([Discord](https://support.discord.com) channel _Team k_ - using your Mitt-UiB Innloggings-ID as user name)
- [ ] Assigned roles and responsibilities for different sections
- [ ] Created a shared Overleaf project from the template
- [ ] Set up a timeline with milestones and internal deadlines
- [ ] Agreed on how to manage references (BibTeX file)

### Before Submission
- [ ] All team members have reviewed the complete document
- [ ] References are complete, properly formatted, and verified against primary sources/DOIs
- [ ] Mandatory **AI Provenance Declaration** is included (tools and how used, or explicit confirmation that no AI was used)
- [ ] Figures are clear and properly captioned
- [ ] Document compiles without errors
- [ ] Page limits are respected (3 to 5 pages research plan + 1.5 to 2.5 pages DMP/ethics)

### Submission Deadline
- [ ] Thursday 28.01.2027, 16:00 - One member submits the team report (as a PDF file) to Mitt-UiB on behalf of the team

---

## Frequently Asked Questions

**Q: Do we need to write code or analyze data?**

A: No. This is a research plan describing what you *would* do. Focus on methodology and reasoning, not implementation.

**Q: How technical should the methods section be?**

A: Technical enough to show you understand the general approaches, but accessible to your teammates with different backgrounds. Explain *why* you choose specific methods, not just *what* they are.

**Q: I am a medical student with limited technical background. How can I contribute?**

A: Your clinical knowledge is essential. You can contribute to the background section (clinical relevance, patient perspective), help ensure the proposed approach makes clinical sense, and lead the ethics discussion. The interdisciplinary nature of the teams means everyone has something valuable to offer.

**Q: I am a BMED365 student who just finished my BSc. Is this project too advanced?**

A: The project is designed to be accessible. You are not expected to have prior expertise in brain tumor imaging or deep learning. Use the provided resources to learn, and remember that describing methods clearly is more important than proposing the most advanced approach.

**Q: Can we propose using methods we have not learned in class?**

A: Yes, as long as you can explain them adequately and justify why they are appropriate. The literature review is part of the learning process.

**Q: How many references should we include?**

A: Quality over quantity. Typically 15 to 25 well-chosen references demonstrate good scholarship without padding.

**Q: Should we focus on one specific aspect or cover everything broadly?**

A: Find a balance. You need breadth to show understanding of the overall workflow, but you can go deeper on one or two aspects that interest your team.

**Q: Can we use graph theory and patient similarity networks instead of deep learning?**

A: Yes. You may propose a PSN-based approach for patient stratification, or combine network analysis with imaging methods. For example, you could extract radiomic features from segmented tumors, then use PSN to identify patient subgroups with different prognoses. See [Lab 1](../Lab1-NetworkSci-PSN/) for practical examples and background material.

**Q: How do we divide work in an interdisciplinary team?**

A: Consider dividing by expertise: medical students might lead on clinical background and ethics, while technical students lead on methods. However, everyone should contribute to all sections. The final product should be coherent, not a collection of separate parts.

---

## Contact and Support

- Course repository: [https://github.com/arvidl/BMED365-2027](https://github.com/arvidl/BMED365-2027)
- For technical questions about LaTeX/Overleaf, consult the [Overleaf documentation](https://www.overleaf.com/learn)
- For questions about the project, contact the course instructors

---

_Last updated: 18 December 2026_

---

<details>
<summary><b>Version History</b></summary>

| Date | Changes |
|------|---------|
| 18 December 2026 | Comprehensive 2026/2027 SOTA update of topics, datasets, tools, and verified references: added cIMPACT-NOW Updates 9 & 11 (2025–2026), RANO 2.0, RANO resect, PET RANO 1.0, BraTS 2024–2026 (Post-Treatment, BraTS-Path, BraTS-Africa), neuroimaging & pathology foundation models (BrainIAC, BrainSegFounder, MedSAM2, VISTA3D, FastGlioma, UNI, CHIEF), 3D spatial omics (Mathur et al.), physics-informed digital twins (GliODIL), MGMT radiogenomics external-validation lesson (Saeed et al.), Metrics Reloaded, CLAIM 2024, TRIPOD+AI, FUTURE-AI, EHDS (2025/327), and EU AI Act Digital Omnibus alignment; replaced legacy/defunct links (DeepNeuro, Papers With Code) with active SOTA tools; audited and corrected author/journal metadata on existing citations; synchronized LaTeX template with SOTA citations and mandatory AI Provenance Declaration |
| 3 December 2026 | Formalized physical on-campus attendance, active individual oral participation, and live Q&A (Tue 26 Jan, Aud 4) as a compulsory, individually registered controlling element required before the final Inspera home exam (aligned with UiB & NOU 2026:14) |
| 2 December 2026 | Added Centaur/Cyborg vs. Conjurer AI provenance policy and mandatory declaration template aligned with the 2027 Home Exam; added cross-links to the BMED365-2027 Hands-On Course Companion PDF, Lab 3 WHO 2021 neurosymbolic glioma notebook (`08-neurosymbolic-ai.ipynb`), and Lab 4 BraTS mpMRI resources |
| January 2026 | Added graph theory and patient similarity networks (PSN) as optional methodological approach; added new PSN section with foundational articles and course resources; updated software tools with NetworkX and SNFtool; added FAQ entry for PSN-based approaches |
| January 2026 | Added team organization for 28 students in 5 teams; updated references to include 2025 publications; adjusted learning objectives and assessment criteria for mixed student audience; expanded guidance for students with different backgrounds; removed M-dashes |
| December 2024 | Initial version |

</details>
