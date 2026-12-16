# Course Description and Topic List

This folder contains detailed course descriptions and topic-specific Beamer presentations for BMED365.

## Main Documents

- [bmed365-2027-hands-on-companion.pdf](./bmed365-2027-hands-on-companion.pdf) ([LaTeX source](./bmed365-2027-hands-on-companion.tex)) — Original open-access (`CC BY-SA 4.0`) narrative Hands-On Course Companion bridging all 90 notebooks, the 7T Kiwi MRI red thread, projects, and exam (inspired by and complementary to Lundervold 2027, Ch. 22 in *Medical Applications of Artificial Intelligence*, 2nd ed., CRC Press, DOI: [10.1201/9781003727644-22](https://doi.org/10.1201/9781003727644-22), and [arvidl/medAI-hands-on](https://github.com/arvidl/medAI-hands-on))
- [course-description-and-topics.pdf](./course-description-and-topics.pdf) ([LaTeX source](./course-description-and-topics.tex)) — Comprehensive course description, learning outcomes, 154-code topic list (`A01–Z15`), and schedule

## Course Posters (A4 Portrait)

Two editable A4 portrait (`210 × 297 mm`) presentation posters introducing BMED365-2027 to prospective Master's and PhD students in biomedicine and life sciences:

- **SVG version (editorial Bento-grid design):** [bmed365-2027-poster-svg.pdf](./bmed365-2027-poster-svg.pdf) ([editable SVG source](./bmed365-2027-poster-svg.svg)) — Layered pure-vector SVG (`210 × 297 mm` millimeter `viewBox`) editable in Inkscape, Illustrator, Affinity Designer, or a text editor
- **LaTeX / TikZ version (Swiss-academic design):** [bmed365-2027-poster-tikz.pdf](./bmed365-2027-poster-tikz.pdf) ([editable LaTeX/TikZ source](./bmed365-2027-poster-tikz.tex)) — Pure `pdflatex` + TikZ poster with top-level `\newcommand` semester metadata macros, native TeX math, `fontawesome5` icons, and `qrcode` blocks
- **Prompt & AI provenance:** [bmed365-2027-poster-prompt-and-provenance.pdf](./bmed365-2027-poster-prompt-and-provenance.pdf) ([Markdown source](./bmed365-2027-poster-prompt-and-provenance.md)) — Exact prompt, AI platform/model, and local build toolchain used to create both posters

## Course AI Assistant (Google NotebookLM)

- **Prompt, source manifest & AI provenance:** [bmed365-2027-assistant-prompt-and-provenance.md](./bmed365-2027-assistant-prompt-and-provenance.md) — Transparent configuration, curated source list, and Socratic *Centaur/Cyborg* tutoring instructions for the free BMED365 Medical AI Assistant in Google NotebookLM (also portable to `chat.uib.no`, `copilot.uib.no`, Claude, ChatGPT, or Gemini)

## Topic Presentations (Beamer)

| Topic | Folder | Description |
|-------|--------|-------------|
| **A - Ethics** | [A-Ethics](./Beamer/A-Ethics/) | Ethical considerations in AI and medicine |
| **B - Image Analysis** | [B-ImageAnalysis](./Beamer/B-ImageAnalysis/) | Medical image analysis fundamentals |
| **D - Deep Learning** | [D-DeepLearning](./Beamer/D-DeepLearning/) | Deep learning concepts and architectures |
| **E - Evaluation** | [E-Evaluation](./Beamer/E-Evaluation/) | Model evaluation metrics and methods |
| **F - Skills** | [F-Skills](./Beamer/F-Skills/) | Technical skills and tools |
| **G - Generative AI** | [G-GenerativeAI](./Beamer/G-GenerativeAI/) | Generative AI and LLMs |
| **M - Machine Learning** | [M-MachineLearning](./Beamer/M-MachineLearning/) | Machine learning fundamentals |
| **N - Graph Theory** | [N-GraphTheory](./Beamer/N-GraphTheory/) | Graph theory and network science |
| **P - PSN** | [P-PSN](./Beamer/P-PSN/) | Patient Similarity Networks |
| **S - Neurosymbolic** | [S-Neurosymbolic](./Beamer/S-Neurosymbolic/) | Neurosymbolic AI approaches |
| **T - Trustworthy** | [T-Trustworthy](./Beamer/T-Trustworthy/) | Trustworthy AI principles |
| **X - XAI** | [X-XAI](./Beamer/X-XAI/) | Explainable AI (XAI) |
| **Y - Computational Imaging** | [Y-ComputationalImaging](./Beamer/Y-ComputationalImaging/) | Computational imaging, 3D segmentation, IMC, MedSAM, and the 7T MRI Kiwi Challenge |
| **Z - Computational Modeling** | [Z-ComputationalModeling](./Beamer/Z-ComputationalModeling/) | Mechanistic ODE/PDE physiological models, morphogenesis, inverse problems, and MRI Digital Twins |

*(Nine folders — `A`, `B`, `D`, `E`, `F`, `G`, `M`, `N`, `S` — also contain optional nested Norwegian translations; `P`, `T`, `X`, `Y`, `Z` are English-only.)*

## Per-Lab Walkthrough Beamer Decks (7 Decks — 100% Lab Parity)

In addition to the 14 conceptual topic decks above, every lab module includes a concise 16:9 practical walkthrough deck (plus the Day-1 [Kiwi 7T MRI teaser](../Lab4-Comp-Imag/Kiwi-challenge/Beamer/main.pdf)):

| Module | Deck |
|--------|------|
| **Quick Start** | [`Lab-QuickStart/Beamer/main.pdf`](../Lab-QuickStart/Beamer/main.pdf) |
| **Lab 0 — Machine Learning** | [`Lab0-ML/Beamer/main.pdf`](../Lab0-ML/Beamer/main.pdf) |
| **Lab 1 — Network Science & PSN** | [`Lab1-NetworkSci-PSN/Beamer/main.pdf`](../Lab1-NetworkSci-PSN/Beamer/main.pdf) |
| **Lab 2 — Deep Learning** | [`Lab2-DL/Beamer/main.pdf`](../Lab2-DL/Beamer/main.pdf) |
| **Lab 3 — Generative AI & LLMs** | [`Lab3-GenAI-LLM/Beamer/main.pdf`](../Lab3-GenAI-LLM/Beamer/main.pdf) |
| **Lab 4 — Computational Imaging** | [`Lab4-Comp-Imag/Beamer/main.pdf`](../Lab4-Comp-Imag/Beamer/main.pdf) |
| **Lab 5 — Computational Modeling** | [`Lab5-Comp-Mod/Beamer/main.pdf`](../Lab5-Comp-Mod/Beamer/main.pdf) |

## Building the Documents

To compile either LaTeX article (`bmed365-2027-hands-on-companion` or `course-description-and-topics`):

```bash
pdflatex bmed365-2027-hands-on-companion.tex
bibtex bmed365-2027-hands-on-companion
pdflatex bmed365-2027-hands-on-companion.tex
pdflatex bmed365-2027-hands-on-companion.tex

pdflatex course-description-and-topics.tex
bibtex course-description-and-topics
pdflatex course-description-and-topics.tex
pdflatex course-description-and-topics.tex
```

Each Beamer presentation in the subfolders can be compiled with:

```bash
cd Beamer/[folder]
pdflatex main.tex
```

To rebuild the A4 course posters:

```bash
# SVG -> PDF
rsvg-convert -f pdf -o bmed365-2027-poster-svg.pdf bmed365-2027-poster-svg.svg

# LaTeX / TikZ -> PDF (run twice so TikZ page anchors settle)
pdflatex bmed365-2027-poster-tikz.tex
pdflatex bmed365-2027-poster-tikz.tex
```

---

*Note: These materials are provided for educational purposes as part of BMED365.*
