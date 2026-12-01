# AI and Health — Introduction

This is a collection of three short, conceptual introductory notebooks about artificial intelligence (AI) and its application in healthcare.

> ### 👋 New to Python or Jupyter? Start Here!
>
> **No prior Python experience is required for these three notebooks.** They are designed as an optional conceptual warm-up *before* Week 1—hands-on Python building blocks start in [**Quick Start: AI-Assisted Python**](../Lab-QuickStart/README.md).
>
> **How to use these notebooks (3 easy steps):**
> 1. **Zero-install in the browser (recommended):** Click any **Open in Colab** badge below, then select **Runtime → Run all** (or step cell-by-cell with `Shift+Enter` / the **▶** button). Running locally with `uv`? Select the `bmed365-2027` kernel and run from top to bottom.
> 2. **Follow the cell labels inside each notebook:**
>    - **▶ Run to view** — behind-the-scenes setup and figure code (collapsed by default so you can focus on the concepts and charts).
>    - **🎛️ Play & explore** — interactive dropdowns, buttons, and quizzes (plus one gentle, optional 4-line edit in Notebook 1).
>    - **🔍 Curious how this works?** — optional expandable plain-English explanations below select code cells.
> 3. **Optional — Use AI as your code translator:** If you expand any hidden cell and wonder what the Python code does, click Google Colab's **✨ Explain code** button—or paste the cell into [chat.uib.no](https://chat.uib.no) and ask: *"Explain what this Python cell does in 3 plain-English sentences for a biomedicine student with no coding background."*

---

## Notebooks

### 1. What is Artificial Intelligence?

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/AI-and-health-intro/1-what-is-ai.ipynb) · [View notebook](./1-what-is-ai.ipynb)

Provides a gentle introduction to artificial intelligence: definitions of AI, the spectrum from narrow AI to hypothetical AGI, the Turing test and its relevance in modern healthcare, practical clinical applications, and a transparent rule-based symptom checker.

- **Interactive demos:** *Is this AI?* quiz, Mini Medical Turing Test, and an interactive Rule-Based Symptom Checker (with an optional 1-minute dictionary-editing challenge).
- **Learning Objectives:**
  - Define artificial intelligence in plain language
  - Distinguish between "narrow" and "general" AI
  - Understand the Turing test and why clinical safety goes beyond sounding human
  - Inspect how a simple rule-based medical system works—and where its limits lie

---

### 2. AI in Healthcare: A Historical Journey

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/AI-and-health-intro/2-ai-history-health.ipynb) · [View notebook](./2-ai-history-health.ipynb)

Traces medical AI from 1950 to 2027—from the Turing Test, ELIZA, and MYCIN to deep learning, FDA-approved autonomous diagnostics, AlphaFold2, generative AI, and the EU AI Act—highlighting lessons learned and 2027–2032 trends.

- **Visualizations:** 75-year milestone timeline, decade-by-decade activity chart, and illustrative 2027 → 2032 healthcare AI maturity comparison.
- **Learning Objectives:**
  - Trace AI's development in a medical context
  - Recognize landmark systems, breakthroughs, and regulatory milestones
  - Learn from historical successes, AI winters, and clinical deployment barriers
  - Reflect on emerging trends and ethical challenges

---

### 3. AI, ML, and DL: Understanding the Terminology

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/arvidl/BMED365-2027/blob/main/AI-and-health-intro/3-ai-ml-dl-differences.ipynb) · [View notebook](./3-ai-ml-dl-differences.ipynb)

Clarifies the nested relationship between Artificial Intelligence (AI), Machine Learning (ML), Deep Learning (DL), and Generative AI/LLMs, introduces the unifying formula $y \approx f(x; \theta)$ used throughout BMED365, and compares approaches on real healthcare scenarios.

- **Interactive demo & visuals:** AI ⊃ ML ⊃ DL diagram, $y \approx f(x; \theta)$ visual breakdown, Topol (2019) multimodal personalized medicine framework, trade-off heatmap, pneumonia X-ray case study, and an interactive **AI Decision Guide** widget.
- **Learning Objectives:**
  - Understand the hierarchical relationship between AI, machine learning, and deep learning
  - Interpret the core formalism $y \approx f(x; \theta)$ and why models approximate ($\approx$) rather than guarantee
  - Compare rule-based AI, traditional ML, and deep learning across clinical trade-offs
  - Choose an appropriate starting approach for concrete healthcare problems

---

## Where to Go Next

Ready to start writing and auditing your own Python code? Continue to [**Quick Start: AI-Assisted Python Programming**](../Lab-QuickStart/README.md) or jump into [**Lab 0: Machine Learning**](../Lab0-ML/README.md).
