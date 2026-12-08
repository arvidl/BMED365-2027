# Data Notes — `mpMRI-glioma/`

*Last updated: 2026-12-08 (2027 edition)*

Both notebooks in `mpMRI-glioma/` use multiparametric brain tumor MRI from the **Medical Segmentation Decathlon (MSD)** — **`Task01_BrainTumour.tar`** (`~7.09 GB` compressed, 484 labeled training + 266 unlabeled test 4D NIfTI volumes; channels `[FLAIR, T1w, T1gd, T2w]`, labels `{0: background, 1: edema, 2: non-enhancing tumor, 3: enhancing tumour}`).

- **Portal:** [Medical Segmentation Decathlon](https://decathlon-10.grand-challenge.org/) (Simpson et al., 2019; Antonelli et al., *Nat Commun* 2022)
- **Fast 50-case subset (`01_medical_imaging.ipynb`):** Downloaded automatically in Colab (or when `DATA_SOURCE = "github_subset"`) from the public course release **`arvidl/BMED365-2026`** (`v1.0-data/brats_subset_50.zip`).
- **Full dataset (`1-BRATS-3D-fastMONAI-extended.ipynb`):** Downloaded automatically via MONAI's `DecathlonDataset(task="Task01_BrainTumour", download=True)`.

> **Git Hygiene:** Raw MSD volumes (`Task01_BrainTumour*`, `decathlon_brain/`, `brats_subset/`) and large legacy 2024 `fastMONAI` model checkpoints (`models/braintumor-model-*.pth`, `*.pkl`) are **git-ignored** in the root `.gitignore` so cloning the repository stays lightweight. Small demo outputs (`results/braintumor/BRATS_634.nii.gz` and `pred_BRATS_634.nii.gz`) remain tracked for quick Freeview/ITK-SNAP inspection.

## Colab Quick Check (Modern Syntax)

```python
import sys
IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    # Install fastMONAI only when running 1-BRATS-3D-fastMONAI-extended.ipynb:
    # %pip install -q fastMONAI
    import torch
    print("CUDA available:", torch.cuda.is_available())
```
