# BMED365-2027 Course Posters — Prompt & AI Provenance

This note documents the prompt, AI tooling, and build provenance behind the two editable A4 portrait course posters in this folder, in keeping with the open-science and AI-transparency principles taught in BMED365.

## Prompt

> "Make cool and informative posters presenting the BMED365 course to it's target audience. Make the posters as A4 portrait, and create two editable versions, one using SVG and one using LaTeX/TikZ. Save the poster's sources and the corresponding PDFs in the Course-description-topics folder."

## AI Tools & Environment

Made **02-Dec-2026** with **Google's Antigravity**, **Gemini 4 Neon, Extra High** on a **MacBook Pro**.

- **AI Coding Platform:** Google Antigravity
- **Model:** Gemini 4 Neon (Extra High)
- **Hardware / OS:** MacBook Pro (macOS)
- **Local Build & Verification Toolchain:**
  - `rsvg-convert` (librsvg 2.63.4) — vector SVG → A4 PDF conversion
  - TeX Live 2025 `pdflatex` (`tikz`, `FiraSans`, `fontawesome5`, `qrcode`) — LaTeX/TikZ compilation and verified QR code generation
  - `pdftoppm` — rendered PNG previews used for visual layout, typography, and A4 dimension inspection

## Generated Files

| Version | Editable Source | Compiled PDF (A4 Portrait) |
|---|---|---|
| **SVG** *(editorial Bento-grid)* | [bmed365-2027-poster-svg.svg](./bmed365-2027-poster-svg.svg) | [bmed365-2027-poster-svg.pdf](./bmed365-2027-poster-svg.pdf) |
| **LaTeX / TikZ** *(Swiss-academic)* | [bmed365-2027-poster-tikz.tex](./bmed365-2027-poster-tikz.tex) | [bmed365-2027-poster-tikz.pdf](./bmed365-2027-poster-tikz.pdf) |

## Rebuilding the PDFs

```bash
# SVG -> PDF
rsvg-convert -f pdf -o bmed365-2027-poster-svg.pdf bmed365-2027-poster-svg.svg

# LaTeX / TikZ -> PDF (run twice so TikZ page anchors settle)
pdflatex bmed365-2027-poster-tikz.tex
pdflatex bmed365-2027-poster-tikz.tex
```

---

*Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) as part of [BMED365-2027](https://github.com/arvidl/BMED365-2027).*
