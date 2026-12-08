# Lab 4: IMC-example using the [steinbock](https://bodenmillergroup.github.io/steinbock) toolkit

> **Local-Only Sub-Environment Notice:** This optional module uses `readimc` + `napari` (Qt desktop GUI, not supported in Google Colab or headless servers; [`nbs/read-pat1-imc.ipynb`](./nbs/read-pat1-imc.ipynb) includes a `matplotlib` preview fallback). It runs in an isolated Python 3.11 `uv` environment defined in [pyproject.toml](./pyproject.toml):

```bash
cd Lab4-Comp-Imag/IMC-example
uv sync
uv run python -m ipykernel install --user --name bmed365imc --display-name "BMED365IMC"
uv run jupyter lab
```

- "_Explain Imaging Mass Cytometry (IMC) to me_"
- "_How to read an .mcd-file in Python using readimc_?" 
- "_Provide 5 recent references on Imaging Mass Cytometry in brain cancer_"

---------------

## Data

<a href="https://doi.org/10.5281/zenodo.7575859"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.7575859.svg" alt="DOI"></a>

<img src="./assets/example-imc-raw-data.png">


-----
Download Patient1.zip (from https://zenodo.org/records/7575859) and save it in the data folder. Unzip the file and you should have the following files in the data folder:
```bash
├── README.md
├── assets
│   └── example-imc-raw-data.png
├── data
│   ├── Patient1.mcd
│   ├── Patient1_pos1_1_1.txt
│   ├── Patient1_pos1_2_2.txt
│   └── Patient1_pos1_3_3.txt
├── pyproject.toml
├── uv.lock
├── nbs
└── refs
```

### Video lectures:

- _Imaging Mass Cytometry in View: Researchers talk about how Imaging Mass Cytometry is driving high-multiplex tissue imaging_  by [Standard BioTools](https://www.standardbio.com/products/technologies/imaging-mass-cytometry) (previously Fluidigm) [[link](https://share.vidyard.com/watch/neWdnyfKFwf7wewcpErsZ6)] (2:31 min)
  
- _Uncovering Cellular Networks by Imaging Mass Cytometry_ by [Bernd Bodenmiller](https://scholar.google.com/citations?user=-crrFJYAAAAJ&hl=en), University of Zurich & ETH Zurich [[link](https://youtu.be/j3DSbg-oB8w?si=0PDiQHuHfvlUy26j)] (27:45 min)
   - see also the [Bodenmiller lab](https://www.bodenmillerlab.com) and their GitHub repo (https://github.com/BodenmillerGroup)

- _Tools and Trailblazers: Data Analysis Strategies and User-Developed Software Approaches_ by Standard BioTools IMC Forum [[link](https://videos.imaging.standardbio.com/watch/13scaWcA12JnXCZg8fsLQh)] (1:55:56 hrs)
   
### Readings:

- Standard BioTools. _Need some tips on getting started with IMC?_ Blog [[link](https://www.standardbio.com/resources/blog-articles/2022/imc-data-analysis-forum-session1)]

- Windhager, J., Zanotelli, V.R.T., Schulz, D. et al.  _An end-to-end workflow for multiplexed image processing and analysis_.  Nat Protoc (2023) [[link](https://doi.org/10.1038/s41596-023-00881-0)] 

- Willie, E., Yang, P., Patrick, E. _The impact of similarity metrics on cell-type clustering in highly multiplexed in situ imaging cytometry data_.  Bioinformatics Advances, Volume 3, Issue 1, 2023, vbad141 [[link](https://academic.oup.com/bioinformaticsadvances/article/3/1/vbad141/7301465)]

- Karimi E. et al., Walsh L.A. _Single-cell spatial immune landscapes of primary and metastatic brain tumours_. Nature 2023;614:555–563 [[Nature (CC-BY)](https://www.nature.com/articles/s41586-022-05680-3) · [PMC9931580](https://pmc.ncbi.nlm.nih.gov/articles/PMC9931580/)] *(the 27 MB PDF is git-ignored; download directly from open access above)*
  
### Repos:

-  _Multiplexed Tissue Imaging Workshop 2023_ (BodenmillerGroup) [[link](https://github.com/BodenmillerGroup/ImagingWorkshop2023)]

-  _steinbock_  [[link](https://github.com/BodenmillerGroup/steinbock)] A toolkit for processing multiplexed tissue images

- _IMC-Brain_ [[link](https://github.com/walsh-quail-labs/IMC_Brain)] Single-cell spatial immune landscapes of primary and metastatic brain tumors (MATLAB).
   - Data on [Zenodo](https://zenodo.org/records/7884599)
   - Nature paper (01 Feb 2023) [link](https://www.nature.com/articles/s41586-022-05680-3)

- _MCD Viewer_ [[link](https://www.standardbio.com/FluidigmSite_Assets/PrdSrv_Software/Software-Packages/MCD_Viewer/MCDViewer_V1.0.560.6_InstallationPack.zip)] A free software for viewing and exporting MCD files (Windows only).

<!--
- _100 Days of NLP </>_ by Raviraja Ghanta [[link](https://github.com/graviraja/100-Days-of-NLP)] A visual guide through NLP with Jupyter notebooks (using colab).
-->


