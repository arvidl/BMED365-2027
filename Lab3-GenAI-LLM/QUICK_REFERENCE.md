# Quick Reference Guide: Generative AI & LLMs in Biomedicine

**BMED365-2027 – Lab 3** · One-page printable summary of core concepts, prompting techniques, safety, regulation, and AI provenance.

---

## Essential Vocabulary

| Term | Definition | Example |
|------|------------|---------|
| **LLM** | Large Language Model modeling $P(x_t \mid x_{<t}; \theta)$ | GPT-5, Claude, Gemini, Qwen |
| **Token** | Subword unit of text (~0.75 English words; fewer for Norwegian/jargon) | `"hypertension"` = 3 tok (`cl100k`) vs `" hypertension"` = 1 tok |
| **Prompt / Context** | Instructions + structured background $\mathbf{X}$ given to the model | System role + clinical vignette + schema |
| **Context Window** | Max tokens (system + input + output + reasoning) per call | Modern cloud: 128K–2M; local: 32K–128K |
| **Temperature ($T$)** | Scales logits before softmax: $\text{softmax}(z/T)$ ($0 \approx$ greedy) | Low (`0.0–0.2`) for facts; fixed on some reasoning models |
| **Hallucination** | Plausible, fluent, factually wrong output (or fabricated citation) | Invented DOI, wrong pediatric drug dose |
| **RAG** | Retrieval-Augmented Generation (retrieve verified chunks + generate) | LLM grounded in PubMed / WHO guidelines |
| **Knowledge Graph** | Structured `(entity, relation, entity)` ontology | WHO CNS5 (2021) glioma classification |

---

## Prompt & Context Engineering Cheat Sheet

### Core Principles
| Principle | Weak | Strong |
|-----------|------|--------|
| **Be specific** | "Tell me about glioma" | "Compare WHO CNS5 criteria for *IDH*-mutant astrocytoma grade 4 vs. *IDH*-wildtype glioblastoma" |
| **Define role & audience** | — | "You are a neuro-oncology mentor explaining to a biomedicine MSc student..." |
| **Specify output format** | — | "Return a 4-column Markdown table with citations; mark unknowns as `NOT PROVIDED`" |
| **Provide clean context** | — | Supply exact excerpt/data instead of relying on parametric memory |

### Techniques
```text
ZERO-SHOT:        "Explain how MGMT promoter methylation affects temozolomide response."

FEW-SHOT:         "Label the WHO CNS5 biomarker role (Diagnostic vs. Predictive):
                   - 1p/19q whole-arm codeletion + IDH-mut → Diagnostic (oligodendroglioma)
                   - CDKN2A/B homozygous deletion (IDH-mut) → Diagnostic (grade 4 astrocytoma)
                   - MGMT promoter methylation → ?"

CHAIN-OF-THOUGHT: "Think step by step before concluding: (1) IDH status, (2) 1p/19q, (3) grading..."
                  (Note: reasoning models reason internally via reasoning_effort; CoT can still be unfaithful!)
```

---

## BMED365 AI Collaboration Modes (*Productive Friction*)

| Mode | Description | Allowed in BMED365? |
|------|-------------|:-------------------:|
| **Centaur** | Clean human–AI division of labor; you control framing & verify every step | **Yes** (with provenance) |
| **Cyborg** | Tight iterative co-reasoning & critique where you remain intellectual author | **Yes** (with provenance) |
| **Conjurer** | End-to-end unverified delegation ("write my report / answer my exam") | **No** |

> **Mandatory Disclosure:** Log AI tools, exact prompts, and supplied context in the **Team Project report**, **Individual Project poster footer**, and the final **Inspera Home Exam** *Aid & AI Disclosure* item (or state explicitly that no AI was used).

---

## Safety & Privacy Checklist

- **NEVER** enter real/identifiable patient data into consumer cloud LLMs without an approved **Data Processing Agreement (DPA)**. *Remember: pseudonymized data is **still personal data** under GDPR Art. 4(5)!*
- For GDPR-compliant institutional access at UiB, use **[chat.uib.no](https://chat.uib.no)** — or run **local open-weights models** (e.g. Ollama / MLX Qwen in Lab 5's `00-test-llm.ipynb`).
- **Always stop and verify:** drug dosages (especially pediatric — e.g. paracetamol max 60–75 mg/kg/day), diagnostic criteria, DOIs/citations (check PubMed / CrossRef), statistical numbers, and lab units (Norway uses IFCC **mmol/mol** for HbA1c).

---

## EU AI Act Quick Reference (`Reg. 2024/1689` + Digital Omnibus `Reg. 2026/1744`)

| Milestone | Status (Jan 2027) | Scope |
|-----------|:-----------------:|-------|
| **2 Feb 2025** | In force | Prohibited AI practices (**Art. 5**, incl. Art. 5(1)(f) emotion-recognition ban in workplace/education, *medical/safety exception*) + **AI literacy (Art. 4)** |
| **2 Aug 2025** | In force | General-Purpose AI (**GPAI**, Chapter V) provider rules |
| **2 Aug 2026** | In force | Transparency obligations (**Art. 50**) |
| **2 Dec 2027** | Upcoming *(rev. by 2026/1744)* | **Annex III** standalone high-risk AI (originally 2 Aug 2026) |
| **2 Aug 2028** | Upcoming *(rev. by 2026/1744)* | **Art. 6(1) & Annex I** high-risk regulated products — incl. **MDR/IVDR Class IIa/IIb/III medical devices** (originally 2 Aug 2027) |

*GDPR health data:* Public hospitals use **Art. 6(1)(e)/(c)** + **Art. 9(2)(h)** (never Art. 6(1)(f) *legitimate interest* for core care!); research uses **Art. 9(2)(j)** / consent + REK safeguards.

---

## XAI Methods at a Glance

| Method | Scope | Typical Use | Key Caveat |
|--------|-------|-------------|------------|
| **SHAP** | Global & local | Tabular ML / TabPFN (`05`, Lab 2 `F2`) | Check class index (`0=Malignant` in `sklearn`!) & 3D slice |
| **LIME** | Local surrogate | Individual text/tabular predictions (`05`) | Unstable across random perturbations / kernel widths |
| **Grad-CAM** | Local spatial | CNN medical images (Lab 2 `C3`, `E3`) | Shows *where*, not *why*; watch shortcut artifacts |
| **Attention** | Token weights | Transformers (`02`, `05`) | Not automatically causal explanation (Jain & Wallace 2019; Wiegreffe & Pinter 2019) |

---

## Model Ecosystem Snapshot (2026–2027)

| Family | Typical Context | Access / Deployment |
|--------|-----------------|---------------------|
| **OpenAI GPT-5 series** (`gpt-5.2` / `gpt-5.4`+) | 400K–1M | Commercial cloud API *(note: `gpt-3.5-turbo` & `gpt-4-turbo` shut down Oct 2026!)* |
| **Anthropic Claude 4.5+ series** | 200K–1M | Commercial cloud API (Sonnet/Opus/Haiku) |
| **Google Gemini 2.5 / 3 series** | 1M–2M | Cloud API (`google-genai`) & Google AI Studio |
| **Open-weights** (`Qwen 2.5/3`, `Llama 3/4`, `DeepSeek-R1`, `Gemma 3`) | 32K–128K+ | Local via Ollama / MLX / vLLM *(privacy-preserving; check license)* |
| **UiB institutional** (`chat.uib.no`) | Varies | Free, DPA-covered for UiB students & staff |

---

## Quick Links

- **UiB Institutional AI Chat (GDPR-safe):** https://chat.uib.no
- **OpenAI Tokenizer:** https://platform.openai.com/tokenizer
- **EU AI Act Explorer:** https://artificialintelligenceact.eu/
- **Datatilsynet (Norway):** https://www.datatilsynet.no/
- **Norwegian Medicines Agency (DMP):** https://www.dmp.no/
- **Felleskatalogen (Norway drug reference):** https://www.felleskatalogen.no/
- **BMED365 Team Project Templates:** [`prompts/grant_writing.txt`](prompts/grant_writing.txt) · [`prompts/project_pitch.txt`](prompts/project_pitch.txt)

---

*Last updated: 2026-12-08 (BMED365-2027 edition)*
