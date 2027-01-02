# BMED365: Computational Imaging, Modeling and AI in Biomedicine (2027)

_NOTE: Content for Spring 2027 is under ongoing revision and updates until the course ~~starts~~... ends ..._


AI tools you may find useful:
- **[BMED365 Medical AI Assistant (Gemini Notebook / NotebookLM)](https://notebook.google.com/notebook/b8790352-211c-4f11-b834-9b3b642629ca)** - Free, course-grounded Socratic *Centaur/Cyborg* study tutor built on the BMED365 Companion, Beamer slide decks, and assessment guidelines (free personal Google account; see [prompt, sources & AI provenance](./Course-description-topics/bmed365-2027-assistant-prompt-and-provenance.md), also reusable in [chat.uib.no](https://chat.uib.no)). *(Never enter real patient data; for protected UiB work, use [chat.uib.no](https://chat.uib.no) or [copilot.uib.no](https://copilot.uib.no).)*
- **[Gemini Notebook (NotebookLM)](https://notebook.google.com/)** - AI-powered research assistant for document analysis and knowledge synthesis
- **[Cursor AI](https://cursor.sh/)** - AI-assisted coding and development
- **[Google Antigravity](https://antigravity.google)** - AI-assisted coding and agent platform

----
<!--
<p>

[<img src="https://deepnote.com/buttons/launch-in-deepnote-small.svg">](https://deepnote.com/launch?url=https%3A%2F%2Fgithub.com%2Farvidl%2FBMED365-2027) &nbsp; [![kaggle](https://camo.githubusercontent.com/a08ca511178e691ace596a95d334f73cf4ce06e83a5c4a5169b8bb68cac27bef/68747470733a2f2f6b6167676c652e636f6d2f7374617469632f696d616765732f6f70656e2d696e2d6b6167676c652e737667)](https://www.kaggle.com/alexanderlundervold/code) &nbsp;  [![Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/) &nbsp; [![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/arvidl/BMED365-2027/HEAD) &nbsp; [![nbviewer](https://raw.githubusercontent.com/jupyter/design/master/logos/Badges/nbviewer_badge.svg)](https://nbviewer.org/github/arvidl/BMED365-2027/tree/main/)
</p>
-->

#### Course Overview
[BMED365](https://www4.uib.no/en/studies/courses/bmed365?start_semester=2027V) explores how artificial intelligence and computational tools are shaping modern biomedicine and healthcare. The course is offered in collaboration with the [Department of Biomedicine](https://www.uib.no/en/biomedisin) at the University of Bergen (UiB) and the Medical AI group at the [Mohn Medical Imaging and Visualization Center](https://mmiv.no) (MMIV).

The course consists of **two blocks**: Block 1 (January) covers foundational AI and computational medicine, and Block 2 (February) focuses on computational imaging and modeling.

#### What You Will Learn
This course provides practical knowledge in **computational thinking**, (bio)medical **image processing**, **machine learning**, **deep learning**, **generative AI**, and **mechanistic computational modeling** (including biophysical **digital twins**) in biomedicine and healthcare. You will learn to apply these skills in the context of **precision medicine** and **personalized medicine**, with a focus on generative AI, graph theory and patient similarity networks (PSN), quantitative imaging, and biomarkers. The course also addresses **ethical** and **regulatory** challenges, including data management and the EU AI Act, providing students with a balanced perspective on **explainable AI** (XAI), **trustworthy AI**, and **innovation** in medical and biomedical AI. Topics such as **neurosymbolic AI** and **agentic AI** are also covered.

**Course Guides & Recommended Reading:**
- **[BMED365-2027 Hands-On Course Companion (PDF)](./Course-description-topics/bmed365-2027-hands-on-companion.pdf)** *(open-access, CC BY-SA 4.0)* — Narrative bridge across all 90 notebooks, the unifying formalism $y \approx f(\mathbf{X}; \theta)$, the recurring 7T Kiwi MRI red thread, projects, and exam. Inspired by and complementary to Arvid Lundervold's book chapter *"Artificial Intelligence and Computational Medicine: A Hands-on Approach"* (Ch. 22 in A. Agah, ed., *Medical Applications of Artificial Intelligence*, 2nd ed., CRC Press, 2027, pp. 325–342, DOI: [10.1201/9781003727644-22](https://doi.org/10.1201/9781003727644-22)) and its 3-notebook open-access synthesis repo [arvidl/medAI-hands-on](https://github.com/arvidl/medAI-hands-on).
- **[Course Description and Topic List (PDF)](./Course-description-topics/course-description-and-topics.pdf)** — Formal course overview, learning outcomes, 154-item topic catalog (`A01–Z15`), and schedule.
- **[NOU 2026:14 & Centaur–Cyborg Expectations (Google Slides)](https://docs.google.com/presentation/d/e/2PACX-1vR-kgCJaCF006yaMXmSBjL9cR86u6_za9YQ918mlnW-CFfjRfqGEnJqsufMv48goWWRMTCgRj1kyiRx/pub?start=false&loop=false&delayms=3000)** — How Norway's official AI in higher education report (*NOU 2026:14*) and *Centaur/Cyborg* principles shape BMED365 content, working habits (*Productive Friction*), AI provenance logging, and evaluation.

**Topic Slide Decks (14 Beamer PDFs, grouped by Block & Lab):**

| Block / Track | Topic Slide Decks (PDF) | Connected Labs & Assessments |
|---|---|---|
| **Block 1 — Foundations** | [F-Skills](./Course-description-topics/Beamer/F-Skills/main.pdf) | [Quick Start](./Lab-QuickStart/README.md) & Labs 0–5 (Python, Colab/`uv`, Productive Friction, Context Engineering) |
| **Block 1 — Classical ML & Graphs** | [M-MachineLearning](./Course-description-topics/Beamer/M-MachineLearning/main.pdf) · [E-Evaluation](./Course-description-topics/Beamer/E-Evaluation/main.pdf) · [N-GraphTheory](./Course-description-topics/Beamer/N-GraphTheory/main.pdf) · [P-PSN](./Course-description-topics/Beamer/P-PSN/main.pdf) | [Lab 0](./Lab0-ML/README.md) (ML & TRIPOD+AI) · [Lab 1](./Lab1-NetworkSci-PSN/README.md) (Graph Theory & PSN) |
| **Block 1 — Deep Learning & GenAI** | [D-DeepLearning](./Course-description-topics/Beamer/D-DeepLearning/main.pdf) · [B-ImageAnalysis](./Course-description-topics/Beamer/B-ImageAnalysis/main.pdf) · [G-GenerativeAI](./Course-description-topics/Beamer/G-GenerativeAI/main.pdf) · [S-Neurosymbolic](./Course-description-topics/Beamer/S-Neurosymbolic/main.pdf) | [Lab 2](./Lab2-DL/README.md) (CNNs & Grad-CAM) · [Lab 3](./Lab3-GenAI-LLM/README.md) (LLMs, RAG, Neurosymbolic) |
| **Block 2 — Imaging & Modeling** | [Y-ComputationalImaging](./Course-description-topics/Beamer/Y-ComputationalImaging/main.pdf) · [Z-ComputationalModeling](./Course-description-topics/Beamer/Z-ComputationalModeling/main.pdf) | [Lab 4](./Lab4-Comp-Imag/README.md) (MRI, BraTS, IMC, Kiwi 7T) · [Lab 5](./Lab5-Comp-Mod/README.md) (ODE/PDE & Digital Twin) |
| **Cross-Cutting — Ethics & Trust** | [X-XAI](./Course-description-topics/Beamer/X-XAI/main.pdf) · [A-Ethics](./Course-description-topics/Beamer/A-Ethics/main.pdf) · [T-Trustworthy](./Course-description-topics/Beamer/T-Trustworthy/main.pdf) | [Lab 3](./Lab3-GenAI-LLM/README.md) · [Team Project](./Team-project/README.md) · [Individual Project](./Individual-project/README.md) · [Exam](./Exam/README.md) |

#### Practical Applications
Through exercises and demonstrations, participants will work with practical applications, including analysis of MRI data, segmentation of medical images, building models for biomarker prediction, and exploring concepts such as [Patient similarity networks](https://pmc.ncbi.nlm.nih.gov/articles/PMC11321866) and [multimodal data analysis](https://www.nature.com/articles/s41591-022-01981-2). As a recurring hands-on "red thread" from Lecture 1 through Lab 4 and Lab 5, we also follow the **[Kiwi 7T MRI Challenge](./Lab4-Comp-Imag/Kiwi-challenge)** — first comparing classical, foundation-model, and 3D deep-learning segmentation methods with semi-verifiable and wet-lab ground-truth validation ([Lab 4](./Lab4-Comp-Imag/Kiwi-challenge)), and then closing the loop with multi-scale anatomy, reaction–diffusion morphogenesis, inverse problems, and a generative 3D Bloch-MRI Digital Twin ([Lab 5](./Lab5-Comp-Mod/Kiwi-challenge)). The course also introduces large language models ([foundation models](https://en.wikipedia.org/wiki/Foundation_model)) and their potential use in healthcare.

#### [Skills and Tools](./Course-description-topics/Beamer/F-Skills/main.pdf)
Students will gain experience with Python programming, [Jupyter notebooks](https://docs.jupyter.org), modern AI tools such as [ChatGPT](https://chatgpt.com), [Gemini](https://gemini.google.com), and [Claude](https://claude.ai), **prompt** and **[context engineering](https://www.promptingguide.ai/guides/context-engineering-guide)**, as well as cloud-based data processing and [AI-assisted coding](https://github.com/resources/articles/ai/ai-coding-tools). Emphasis is placed on open science and reproducible research practices to prepare students for both academic and practical situations.

#### Team Project (Compulsory, Block 1)
The course includes a compulsory [team project](./Team-project) titled *"Precision Medicine and Quantitative Imaging in Glioblastoma"*. Students collaborate in interdisciplinary teams to develop a research plan (grant proposal sketch, written in English with a mandatory AI Provenance Declaration) that combines imaging technology, biomarkers, and machine learning, and present it in a **mandatory in-person group oral presentation with Q&A** (all team members participate, Tue 26 Jan, Aud 4).

#### Individual Project (Compulsory, Block 2)
In Block 2, students complete a compulsory [individual project](./Individual-project) defined by the student within the scope of the course. It comprises a digital poster PDF (with an AI Provenance footer) and an **in-person individual oral "speed poster" presentation with live unscripted Q&A and mandatory critical AI reflection** (Wed 10 Feb, 9a110bp).

#### Assessment & Exam (Pass/Fail)
Both compulsory on-campus oral project activities (Team Project presentation & report; Individual Project poster & individual oral speed-poster defense/Q&A) require physical attendance, serve as **supervised, individually registered controlling elements**, and must be approved by the course coordinator before sitting the final **2-hour digital home exam in Inspera** (Fri 5 Mar 2027, 09:00–11:00; MCQs + free-text essays, no coding; all aids including AI permitted only in *Centaur/Cyborg* mode—no *Conjurer* delegation—with a dedicated, mandatory **Aid & AI Disclosure** question; see [Exam/README.md](./Exam/README.md)).

#### Why Take This Course?
BMED365 is an opportunity to acquire valuable skills and insights in the use of AI in medicine and healthcare, and with a special focus on computational imaging and modeling.

#### Open Access Material
All course material is openly available at [this](https://github.com/arvidl/BMED365-2027) GitHub repository.

#### For Enrolled Students
**Note**: Students enrolled in the course will find additional practical information, announcements, and the **course Discord invite link** (used for live Q&A and team project channels) on [MittUiB](https://mitt.uib.no/courses/62278).

-  For **academic questions** about the course, contact course coordinator [Arvid Lundervold](https://www.uib.no/en/persons/Arvid.Lundervold) (UiB).

- For **practical or administrative inquiries**, contact the Studies Section at the Department of Biomedicine at studie.biomed@uib.no

#### Start Here — Minimum Path for Beginners
> **New to Python or AI? You do *not* need to complete all 90 notebooks!**
> 1. **Zero-install start:** Click any **Open in Colab** badge to run notebooks in your browser with a free GPU (local `uv` setup is optional; see [Running Jupyter Notebooks](#running-jupyter-notebooks)).
> 2. **Optional conceptual warm-up (before Week 1):** Browse [AI and Health – Introduction](./AI-and-health-intro/README.md) (3 short, gentle notebooks on what AI/ML/DL are).
> 3. **Week 1 Python pre-work → Week 2 live clinic:** If you are new to Python, try Modules 1–2 (~30–45 min) of [**Quick Start: AI-Assisted Python**](./Lab-QuickStart/README.md) in Google Colab during Week 1 alongside Lab 0 and Lab 1; we then meet live on **Tue 12 Jan** for the full hands-on Python & debugging clinic.
> 4. **Follow the priority tiers:** Focus on **Core** notebooks first (marked in each lab's README) and treat **Optional / Extended** notebooks as self-study or Block 2 Individual Project inspiration.
> 5. **Ask questions early:** Join the course Discord server via the invite link on [MittUiB](https://mitt.uib.no/courses/62278).


<img src="./assets/cc_by_sa.png" width="75"> The course content is offered under a <b><a href="http://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a></b> license unless otherwise stated.

> **AI Co-Creation & Transparency:** Course architecture, biomedical curation, and academic quality assurance are led by [Arvid Lundervold](https://www.uib.no/en/persons/Arvid.Lundervold) (`@arvidl`, UiB & MMIV). In keeping with the open-science and AI-reflection principles taught in BMED365, notebooks, slides, and documentation in this 2027 edition are co-developed, tested, and maintained using agentic AI coding platforms — **[Claude Code](https://claude.ai)** (Anthropic), **[Google Antigravity](https://antigravity.google)** (Google), **[Cursor](https://cursor.com)** (Anysphere), and **[Codex](https://openai.com/codex/)** (OpenAI) — with per-commit provenance recorded via `Co-authored-by:` Git trailers.

--------

---

*This course is offered in collaboration with the [Mohn Medical Imaging and Visualization Center (MMIV)](https://mmiv.no) and builds on previous versions of the BMED365 course.*

## Tentative Schedule

*Block 1 (January): foundational AI and computational medicine. Block 2 (February): computational imaging and modeling.*

*Lecturer: Arvid Lundervold (AL), UiB*

| Week | Date       | Time           | Activity                                                        | Lecturer | Location | Block         |
|------|------------|----------------|------------------------------------------------------------------|----------|----------|---------------|
| 1    | Mon 04.01.2027 | 10:15–14:00    | [Information](https://docs.google.com/presentation/d/e/2PACX-1vSUzLJUH1Z6uY9AmtnNFlLCQTLi7LGWe9CUlPs0W9Q1i_DpJQo5cm7Nzb09oj_iww_faonos6sKBtuv/pub?start=false&loop=false&delayms=3000), [NOU 2026:14 & Centaur–Cyborg](https://docs.google.com/presentation/d/e/2PACX-1vR-kgCJaCF006yaMXmSBjL9cR86u6_za9YQ918mlnW-CFfjRfqGEnJqsufMv48goWWRMTCgRj1kyiRx/pub?start=false&loop=false&delayms=3000), motivation [[medAI](https://docs.google.com/presentation/d/e/2PACX-1vRW8OpEevf4C4PbwzrjgNwWpyDabl8VWC8hJp6JUKTEf5w4RgoNxYBY5ZLshtYJY-NiMss83I-tfxZ1/pub?start=false&loop=false&delayms=3000)] [[CompMed](https://docs.google.com/presentation/d/e/2PACX-1vS6pP64igWpk-58UbNE5QtN2XLsrEyNVLsn8rBy8ef-CkKKZhlJeuIvUhKfxHsXju9Qdrv4sjnHXb_i/pub?start=false&loop=false&delayms=3000)] [[Kiwi teaser: google slides](https://docs.google.com/presentation/d/e/2PACX-1vTeaT8uVZ4xyLhVOuMZW-zEXDX0lIhRhtgpeIvyxdFH0pghw5lHVHAaSCHnWTGugeH1h1Wd7MZtXwdn/pub?start=false&loop=false&delayms=3000) · [beamer](https://github.com/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Kiwi-challenge/Beamer/main.pdf)], [SW installation](#running-jupyter-notebooks) [[google slides](https://docs.google.com/presentation/d/e/2PACX-1vTjYb7awASOUm96MdMwX4bk-jxaCuRPw8AI16FjMvBG_RNKNqxMJUqwmVo6fbxixT9FDkiDXw4CLG3m/pub?start=false&loop=false&delayms=3000)] and practical intro *(+ optional [Quick Start](./Lab-QuickStart/README.md) Colab pre-work)* | AL       | 9a110bp  |    1          |
| 1    | Wed 06.01.2027 | 14:15–16:00    | [SW installation](#running-jupyter-notebooks) [[slides](https://docs.google.com/presentation/d/e/2PACX-1vTjYb7awASOUm96MdMwX4bk-jxaCuRPw8AI16FjMvBG_RNKNqxMJUqwmVo6fbxixT9FDkiDXw4CLG3m/pub?start=false&loop=false&delayms=3000)], tools, teams, [Team Project](./Team-project) and<br> [Lab 0](./Lab0-ML/README.md) (ML) [[slides](https://docs.google.com/presentation/d/e/2PACX-1vQtNWIps34ApH9fXAplVT6aMzBL8gT00pRqaBtGmExc_M9KLVpu7YDFDJWL5V3rPNG3Md6EdUaeShZ4/pub?start=false&loop=false&delayms=3000)]| AL       | 9a110bp  |    1          |
| 1    | Fri 08.01.2027 | 10:15–13:00    | [Lab 0](./Lab0-ML/README.md) (ML) [[lab beamer](https://github.com/arvidl/BMED365-2027/blob/main/Lab0-ML/Beamer/main.pdf) · [M-ML](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/M-MachineLearning/main.pdf)], [Lab 1](./Lab1-NetworkSci-PSN/README.md) (Network Science & PSN) <br> [[lab beamer](https://github.com/arvidl/BMED365-2027/blob/main/Lab1-NetworkSci-PSN/Beamer/main.pdf) · [google slides](https://docs.google.com/presentation/d/e/2PACX-1vTGlb33QLg_uIJ1a_abJKemS1_clBrsH5k8VNl7w-X2ywdjafvFzxV57BWEIIlg_0rBeafZyyRtCi-K/pub?start=false&loop=false&delayms=3000) · [N-GraphTheory](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/N-GraphTheory/main.pdf) · [P-PSN](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/P-PSN/main.pdf)] | AL       | 9a110bp  |    1          |
| 2    | Tue 12.01.2027 | 09:15–13:00    | [Quick Start](./Lab-QuickStart/README.md): AI-assisted Python programming & live debugging clinic <br>  [[beamer slides](https://github.com/arvidl/BMED365-2027/blob/main/Lab-QuickStart/Beamer/main.pdf)]          | AL       | 9a110bp  |    1          |
| 2    | Fri 15.01.2027 | 08:15–13:00    | [Lab 2](./Lab2-DL/README.md) (Deep Learning) <br> [[lab beamer](https://github.com/arvidl/BMED365-2027/blob/main/Lab2-DL/Beamer/main.pdf) · [google slides](https://docs.google.com/presentation/d/e/2PACX-1vQ1vgZxYk020gj0LgsdkTYl3sA23wvEIguTq1JhTrOXYfjcqTNOLefM0WW0luomCGFtOHufgD3RAVs7/pub?start=false&loop=false&delayms=3000) · [D-DeepLearning](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/D-DeepLearning/main.pdf) · [B-ImageAnalysis](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/B-ImageAnalysis/main.pdf) · [X-XAI](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/X-XAI/main.pdf)] | AL       | 9a110bp  |    1          |
| 3    | Mon 18 - Sun 24 |                | [TEAM PROJECT](./Team-project) (team collaboration during the week)        |          |          |    1          |
| 3    | Tue 19.01.2027 | 08:15–12:00    | [Lab 3](./Lab3-GenAI-LLM/README.md) (Generative AI + Large Language Models) <br> [[lab beamer](https://github.com/arvidl/BMED365-2027/blob/main/Lab3-GenAI-LLM/Beamer/main.pdf) · [google slides](https://docs.google.com/presentation/d/e/2PACX-1vS5wcRaGUq8VJUOkKBBuOzSnglKO2lN1axv0_LsTMriSvLjRnX65VMh423AibTcLocxGxxS7Le2bdcG/pub?start=false&loop=false&delayms=3000) · [G-GenAI](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/G-GenerativeAI/main.pdf) · [X-XAI](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/X-XAI/main.pdf) · [A-Ethics](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/A-Ethics/main.pdf) · [T-Trustworthy](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/T-Trustworthy/main.pdf) · [S-Neurosymbolic](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/S-Neurosymbolic/main.pdf)] | AL       | 9a110bp  |    1          |
| 3    | Tue 19.01.2027 | 13:15–16:00    | Meet-up for [Team Project](./Team-project) – brainstorming and coaching           | AL       | 9a110bp  |    1          |
| 4    | Mon 25 - Sat 30 |                | [INDIVIDUAL PROJECT](./Individual-project) (on your own during the week)                |          |          |    2          |
| 4    | Mon 25.01.2027 | 10:15–12:00    | Motivation, demonstration<br> - image processing [[slides](https://docs.google.com/presentation/d/e/2PACX-1vS1HPWw25dK-pVyicXSDSCiZsMfQn7aeZh6V-6DyUhBBRufqp6iR16sylAxA2QamyFQLsyanIboJjkN/pub?start=false&loop=false&delayms=3000)]                          | AL       | 9a110bp  |    2          |
| 4    | Tue 26.01.2027 | 08:15–10:00    | [TEAM PROJECT](./Team-project) – **mandatory in-person group oral presentations & Q&A**                       | AL       | Aud 4    |    1          |
| 4    | Thu 28.01.2027 | 16:00          | **Deadline:** [Team Project](./Team-project) report submission (PDF on MittUiB) |          | MittUiB  |    1          |
| 5    | Mon 01 - Sat 06 |                | [INDIVIDUAL PROJECT](./Individual-project) (on your own during the week)                | AL       |          |    2          |
| 6    | Mon 08 - Sat 13 |                | [INDIVIDUAL PROJECT](./Individual-project) (on your own during the week)                | AL       |          |    2          |
| 6    | Mon 08.02.2027 | 08:15–10:00    | [Lab 4](./Lab4-Comp-Imag/README.md) (Computational Imaging) <br> [[lab beamer](https://github.com/arvidl/BMED365-2027/blob/main/Lab4-Comp-Imag/Beamer/main.pdf) · [google slides](https://docs.google.com/presentation/d/e/2PACX-1vQX01gO0c6tJ_TRz2OQjlFkwQXc0OsNSxnKRGUw58sLZp6uGy17txIy5aUbDSiBy3tABEmqfibNtNwV/pub?start=false&loop=false&delayms=3000) · [Y-CompImaging](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/Y-ComputationalImaging/main.pdf) · [B-ImageAnalysis](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/B-ImageAnalysis/main.pdf) · [Kiwi challenge](./Lab4-Comp-Imag/Kiwi-challenge/README.md)] | AL       | 9a110bp  |    2          |
| 6    | Tue 09.02.2027 | 23:59          | **Deadline:** [Individual Project](./Individual-project) digital poster submission (PDF on MittUiB) |          | MittUiB  |    2          |
| 6    | Wed 10.02.2027 | 08:15–12:00    | [INDIVIDUAL PROJECT](./Individual-project) – **mandatory in-person individual speed-poster oral presentations & Q&A**      | AL       | 9a110bp  |    2          |
| 7    | Mon 15.02.2027 | 08:15–10:00    | Motivation, demonstration <br> - modeling  [[slides](https://docs.google.com/presentation/d/e/2PACX-1vQ379CEck_b_rA7prSAi3S7vsRTpgCFymsTSUyO8ZwyCgjniQzSbBiyuM6OmABiIWkl5Aa4-FaQmkP2/pub?start=false&loop=false&delayms=3000)]                        | AL       | 9a110bp  |    2          |
| 7    | Fri 19.02.2027 | 08:15–10:00    | [Lab 5](./Lab5-Comp-Mod/README.md) (Computational Modeling) <br> [[lab beamer](https://github.com/arvidl/BMED365-2027/blob/main/Lab5-Comp-Mod/Beamer/main.pdf) · [google slides](https://docs.google.com/presentation/d/e/2PACX-1vTN-ccwXAH4e4zPwH_XW7mBC2bjy08wtwo9zvn6wQnxBUjy5Cbls1YyunhjgprbvNvU8cGR8YDRqyxz/pub?start=false&loop=false&delayms=3000) · [Z-CompModeling](https://github.com/arvidl/BMED365-2027/blob/main/Course-description-topics/Beamer/Z-ComputationalModeling/main.pdf) · [Kiwi Digital Twin](./Lab5-Comp-Mod/Kiwi-challenge/README.md)] | AL       | 9a110bp  |    2          |
| 8    | Fri 26.02.2027 | 08:15–10:00    | Summary & reflections <br> [[google slides](https://docs.google.com/presentation/d/e/2PACX-1vQKVKTWPB477w6mXiVs5boEdcQOc1C9HSHgLJIVzdI4bF1ZWWXMCZGYBn0R54lmkJdK1fNJdM39mZ0Q/pub?start=false&loop=false&delayms=3000)] [["AI vs HI"](https://docs.google.com/presentation/d/e/2PACX-1vSdq9Hw0iF9ZJ3CaxvtYGPawTUs_3tJd02VyrsnTCjEY7OuvwRyVM9b33n4IqrVYBFPtYsWK-5uD5Ml/pub?start=false&loop=false&delayms=3000)]                                    | AL       | 9a110bp  |    2          |
| 9    | Fri 05.03.2027 | 09:00–11:00    | **[HOME EXAM (Inspera)](./Exam/README.md)** *(requires approved mandatory oral projects)* |          |          |   Exam        |

---

## Labs and Projects

### Block 1

| Activity | Topic | Description |
|:---------|:------|:------------|
| [**AI & Health Intro**](./AI-and-health-intro/README.md) | Optional Pre-Reading | Gentle conceptual intro: what AI is, medical AI history, and AI vs. ML vs. DL |
| [**Quick Start**](./Lab-QuickStart/README.md) | AI-assisted Python | Python programming with *Productive Friction* (recommended Week 1 Colab pre-work + Tue 12 Jan live workshop) |
| [**Lab 0**](./Lab0-ML/README.md) | Machine Learning | Basic machine learning with `scikit-learn` (core) and optional AutoML with `PyCaret` |
| [**Lab 1**](./Lab1-NetworkSci-PSN/README.md) | Network Science & PSN | Graph theory, network analysis, and patient similarity networks with NetworkX |
| [**Lab 2**](./Lab2-DL) | Deep Learning | Neural networks and deep learning for medical image analysis |
| [**Lab 3**](./Lab3-GenAI-LLM) | Generative AI & LLM | Large language models and generative AI in medicine, prompt and context engineering |
| [**Team Project**](./Team-project) | Precision Medicine & Glioblastoma | Research plan for quantitative imaging and AI in brain tumors |

### Block 2

| Activity | Topic | Description |
|:---------|:------|:------------|
| [**Lab 4**](./Lab4-Comp-Imag) | Computational Imaging | MRI analysis, 3D segmentation (glioma mpMRI & the [Kiwi 3D Seed Challenge](./Lab4-Comp-Imag/Kiwi-challenge)), and imaging mass cytometry (IMC) |
| [**Lab 5**](./Lab5-Comp-Mod) | Computational Modeling | Biomedical modeling: action potentials, tumor growth, cardiovascular flow, muscle force, cell signaling, kidney filtration, DCE-MRI, wound healing, computational consciousness in LLMs, and the [Kiwi Morphogenesis & 7T MRI Digital Twin](./Lab5-Comp-Mod/Kiwi-challenge) |
| [**Individual Project**](./Individual-project) | Student-defined | Personal project within the scope of the course, presented as a digital speed poster |

---

## Running Jupyter Notebooks

> **Walkthrough slides:** [SW Installation & Practical Intro (Google Slides)](https://docs.google.com/presentation/d/e/2PACX-1vTjYb7awASOUm96MdMwX4bk-jxaCuRPw8AI16FjMvBG_RNKNqxMJUqwmVo6fbxixT9FDkiDXw4CLG3m/pub?start=false&loop=false&delayms=3000)

All notebooks in the course can be run **for free** in two ways:

| | [Run locally](#option-1-run-locally-macos-apple-silicon-or-linux) | [Run in Google Colab](#option-2-run-in-the-cloud-google-colab) |
|---|---|---|
| **Works on** | macOS with Apple Silicon (M1–M5), Linux | Any computer with a web browser |
| **Installation** | About 15 minutes, once | None |
| **Requires** | About 6 GB of free disk space | A Google account |
| **Best for** | Working offline, own data, full control | Getting started quickly, free GPU |

You can freely mix the two, e.g. use Colab in class and work locally on your project.

### Option 1: Run locally (macOS Apple Silicon or Linux)

The course environment is managed with [uv](https://docs.astral.sh/uv/). uv downloads the right Python version (3.12) and all course packages for you, so you do **not** need to install Python, Anaconda or Miniconda first. The steps are the same on macOS and Linux unless stated otherwise. All commands are typed in a terminal (macOS: the *Terminal* app).

#### Step 1 – Install git

| System | Command |
|---|---|
| macOS (M1–M5) | `xcode-select --install` (skip if `git --version` already prints a version) |
| Linux (Ubuntu/Debian) | `sudo apt update && sudo apt install -y git curl` |

#### Step 2 – Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Close the terminal and open a new one, then check that it works:

```bash
uv --version
```

On macOS you can alternatively use [Homebrew](https://brew.sh): `brew install uv`.

#### Step 3 – Download the course material

```bash
git clone https://github.com/arvidl/BMED365-2027.git
cd BMED365-2027
```

The repository is large (more than 1 GB), so this can take several minutes.

#### Step 4 – Create the course environment

```bash
uv sync
```

This creates a folder `.venv/` inside `BMED365-2027` containing Python 3.12 and exactly the package versions listed in [uv.lock](./uv.lock) (about 3 GB; allow 5–10 minutes the first time).

#### Step 5 – Register the Jupyter kernel (once)

From the `BMED365-2027` folder, register the course environment as a Jupyter kernel:

```bash
uv run python -m ipykernel install --user --name bmed365-2027
```

In Jupyter or Cursor, choose **bmed365-2027** for every notebook except the three that have their own `uv` environment. Register each of those once, from the `BMED365-2027` folder:

```bash
(cd Lab0-ML/pycaret-env && uv run python -m ipykernel install --user --name pycaret-bmed365 --display-name "Python (BMED365 - PyCaret)")
(cd Lab4-Comp-Imag/IMC-example && uv run python -m ipykernel install --user --name bmed365imc --display-name "BMED365IMC")
(cd Lab5-Comp-Mod/MLX-Bio-Qwen && uv run python -m ipykernel install --user --name mlx-bio --display-name "Python (BMED365 - MLX Bio)")
```

Then choose **Python (BMED365 - PyCaret)**, **BMED365IMC**, or **Python (BMED365 - MLX Bio)** for those notebooks.

Notebooks are saved so both Colab and this local kernel work. `name` stays `python3`, which is the only Python kernel Colab knows. `display_name` is the kernel you select locally (`bmed365-2027`, or one of the three names above). Colab does not use `pyproject.toml`; packages there come from the installs inside the notebook.

#### Step 6 – Check the installation

```bash
uv run python -c "import torch, tensorflow as tf; print('PyTorch', torch.__version__, '| TensorFlow', tf.__version__); print('Apple GPU (MPS):', torch.backends.mps.is_available(), '| NVIDIA GPU (CUDA):', torch.cuda.is_available())"
```

- **macOS (M1–M5):** you should see `Apple GPU (MPS): True`. PyTorch then uses the built-in Apple GPU.
- **Linux with an NVIDIA GPU:** you should see `NVIDIA GPU (CUDA): True`. This requires an up-to-date NVIDIA driver (check with `nvidia-smi`); you do not need to install CUDA separately.
- **Linux without an NVIDIA GPU:** both are `False`. Everything still runs, on the CPU.

#### Step 7 – Start Jupyter

Always start from the `BMED365-2027` folder:

```bash
uv run jupyter lab
```

JupyterLab opens in your web browser. Navigate to a lab folder (e.g. `Lab1-NetworkSci-PSN/notebooks`), open a notebook, and if asked for a kernel choose **bmed365-2027**. Stop Jupyter with `Ctrl-C` in the terminal.

**Using VS Code or Cursor instead?** Open the `BMED365-2027` folder, open a notebook, click *Select Kernel* and choose the Python environment in `.venv` (or the *bmed365-2027* Jupyter kernel).

#### Keeping up to date

The course material is updated during the semester. To get the latest version:

```bash
cd BMED365-2027
git pull
uv sync
```

> **Tip:** `git pull` can fail if you have edited the course notebooks. Work on **copies** (e.g. `my-01-networkx_tutorial.ipynb`), or keep your own work in a folder named `MyStuff/`, which git ignores.

#### If something goes wrong

| Problem | Solution |
|---|---|
| `uv: command not found` | Open a new terminal window. If it still fails, repeat Step 2. |
| Kernel `bmed365-2027` is not found | Repeat Step 5 from inside the `BMED365-2027` folder. |
| `ModuleNotFoundError` in a notebook | Check that the kernel is **bmed365-2027** (top right in Jupyter), then run `uv sync` again. |
| The environment seems broken | Delete it and start over: `rm -rf .venv` followed by `uv sync`. |

See [pyproject.toml](./pyproject.toml) for the complete list of packages. A few notebooks use their own separate environment (PyCaret in Lab 0, IMC in Lab 4, MLX in Lab 5); this is described in the respective lab folders.

> **Other systems:** These instructions cover macOS with Apple Silicon and Linux. On Windows or an Intel-based Mac, we recommend Google Colab (below).

### Option 2: Run in the cloud (Google Colab)

[Google Colab](https://colab.research.google.com) is a free, cloud-based service that lets you run Jupyter notebooks directly in your web browser, with nothing to install, built-in AI assistance (Gemini) and free access to a GPU.

**Requirement:** a **Google account**. If you don't have one, create one for free at [accounts.google.com](https://accounts.google.com).

#### Step 1 – Open a notebook

Each lab's README lists its notebooks with an [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/) badge. Click the badge and the notebook opens in Colab.

Alternatively, go to [colab.research.google.com](https://colab.research.google.com), choose **File → Open notebook → GitHub**, type `arvidl/BMED365-2027` and pick a notebook from the list.

#### Step 2 – Save your own copy

A notebook opened from GitHub is read-only: you can run and edit it, but your changes are **not saved**. Choose **File → Save a copy in Drive** first. Your copy is stored in the folder *Colab Notebooks* in your Google Drive, and you continue working in that copy.

#### Step 3 – Turn on the GPU (when needed)

For the deep learning notebooks (Lab 2, parts of Lab 3 and Lab 4), choose **Runtime → Change runtime type → T4 GPU → Save**. For the other notebooks the default (CPU) is fine.

#### Step 4 – Run the notebook

Run a cell with `Shift+Enter`, or everything with **Runtime → Run all**. The first time, Colab warns that the notebook was not authored by Google; choose **Run anyway**.

- **Packages:** Colab comes with most packages preinstalled. Notebooks that need more install them in one of their first cells (`!pip install ...`), so run the cells from the top.
- **Data:** most notebooks download the data they need automatically when run in Colab.

#### Good to know

| Topic | What it means |
|---|---|
| **Sessions are temporary** | Colab disconnects after a period of inactivity, and files created during a session (downloaded data, trained models, figures) are then deleted. Your notebook copy in Drive is kept. After a disconnect, choose **Runtime → Run all** to continue. |
| **Keeping files** | Download them from the file panel (folder icon on the left), or mount your Google Drive with `from google.colab import drive; drive.mount('/content/drive')` and save to `/content/drive/MyDrive/`. |
| **API keys** | Some notebooks use keys for e.g. Kaggle, Hugging Face, OpenAI or Anthropic. Never paste a key into a notebook. Store it under **Secrets** (key icon on the left) and give the notebook access to it. |
| **GPU quota** | The free GPU has usage limits. Switch back to CPU when you don't need it, and close the tab when you are done. |
| **AI help** | Click the Gemini icon to ask questions about the code or have an error explained. |
| **Local-only notebooks** | A few notebooks cannot run live in Colab because they require Python 3.11 (`03-PyCaret_quickguide.ipynb` in Lab 0), a desktop Qt GUI (`IMC-example/nbs/read-pat1-imc.ipynb` with `readimc` + `napari` in Lab 4), or local models (Ollama in `00-test-llm.ipynb`; local 72B MLX mode in Lab 5, which needs a Mac with Apple Silicon). Run these locally instead. |
| **Colab-only notebook** | [`1-BRATS-3D-fastMONAI-extended.ipynb`](./Lab4-Comp-Imag/mpMRI-glioma/1-BRATS-3D-fastMONAI-extended.ipynb) uses `fastMONAI` (whose `fastai` pins conflict with the local `uv` environment) and is intended to run in Google Colab with a free T4 GPU. |

> **Tip:** Regardless of which option you choose, all course material is free and openly available. Choose the solution that works best for you!

---

### Previous Versions of the BMED365 Course
_"Computational imaging, modelling and AI in biomedicine"_

| **Year**                    | Link             |
| --------------------------- |  --              | 
|2026 |https://github.com/arvidl/BMED365-2026 |
|2025 |https://github.com/MMIV-ML/BMED365-2025 |
|2024 |https://github.com/MMIV-ML/BMED365-2024 |


### Previous Versions of the BMED360 Course
_"In Vivo Imaging and Physiological Modelling"_

| **Year**                    | Link             |
| --------------------------- |  --              | 
|2021 |https://github.com/computational-medicine/BMED360-2021 |
|2020 |https://github.com/computational-medicine/BMED360-2020 |

Updated: 2027-01-02
