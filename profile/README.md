<!--
  This file belongs at:  CReM-BU/.github/profile/README.md
  GitHub renders it as the organization landing page at github.com/CReM-BU
  The paper index can be regenerated from each repo's CITATION.cff — see
  .github/workflows/build-index.yml in this same repo.
-->

<h1 align="center">Center for Regenerative Medicine</h1>
<p align="center">
  <b>Boston University & Boston Medical Center</b><br>
  Analysis code, interactive data explorers, and reusable tools from CReM.
</p>
<p align="center">
  <a href="https://crem.bu.edu/">crem.bu.edu</a> ·
  <a href="https://crem-bu.shinyapps.io/CReM-BioinformaticsCore/">Bioinformatics Core</a> ·
  <a href="https://forms.gle/khxt2F6NDrFoWxut9">Request an analysis</a>
</p>

---

CReM studies various aspects of developmental biology, stem cells, regeneration and injury, cell lineage specification and disease modeling with a major focus on induced Pluripotent Stem Cells or iPSCs. The **Bioinformatics Core**
supports that work with single-cell and bulk transcriptomics, multiome, spatial
transcriptomics and epigenomics analysis.

Everything here falls into one of three groups.

## Papers

Analysis code accompanying published and preprinted work. Each repository pairs a
manuscript with the scripts that produced its figures, and points at the public
data the scripts consume.

| Paper | Year | Repository | Data | Explore |
|---|---|---|---|---|
| [Patient-specific iPSCs carrying an *SFTPC* mutation reveal the intrinsic alveolar epithelial dysfunction at the inception of interstitial lung disease](https://doi.org/10.1016/j.celrep.2021.109636)<br><sub>Alysandratos et al., *Cell Reports*</sub> | 2021 | [Alysandratos_iAEC2s](https://github.com/CReM-BU/Alysandratos_iAEC2s) | [GSE160801](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE160801) · [PXD022334](https://www.ebi.ac.uk/pride/archive/projects/PXD022334) | — |
| [Multi-modal profiling of human fetal liver hematopoietic stem cells reveals the molecular signature of engraftment](https://doi.org/10.1038/s41467-022-28616-x)<br><sub>Vanuytsel et al., *Nature Communications*</sub> | 2022 | [Vanuytsel_hPSC](https://github.com/CReM-BU/Vanuytsel_hPSC) | [GSE160251](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE160251) | — |
| [KMT2D-deficiency destabilizes lineage progression in immature neural progenitors](https://doi.org/10.1080/28361512.2025.2599802)<br><sub>Golden et al., *Epigenetics Reports*</sub> | 2025 | [KMT2D_Organoids](https://github.com/CReM-BU/KMT2D_Organoids) | [GSE302350](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE302350) | — |
| [AT2-intrinsic Z-AAT expression drives conserved inflammatory and proteotoxic stress responses and predisposes to emphysema](https://doi.org/10.64898/2026.04.06.715869)<br><sub>Merritt et al., *bioRxiv* preprint — under peer review</sub> | 2026 | [Merritt_AATD](https://github.com/CReM-BU/Merritt_AATD) | <sub>at publication</sub> | — |
| <sub>Manuscript under peer review</sub> | — | [Ayers_KRT17](https://github.com/CReM-BU/Ayers_KRT17) | <sub>at publication</sub> | — |

## Tools

Reusable software, not tied to one manuscript.

| Tool | What it does |
|---|---|
| [cellxplorer](https://github.com/CReM-BU/cellxplorer) | Interactive cell selection and fast marker exploration, built on ShinyCell + Plotly |
| [ShinyCell_color](https://github.com/CReM-BU/ShinyCell_color) | ShinyCell with configurable color palettes |
| [Vilker_Helper_Files](https://github.com/CReM-BU/Vilker_Helper_Files) | Shared helper notebooks and utility functions for Core analyses |

## Internal

The Core maintains an index of every dataset generated at CReM — platform, species,
reporters, analyst, GEO accession and visualization links — searchable on the
[Bioinformatics Core site](https://crem-bu.shinyapps.io/CReM-BioinformaticsCore/)
(CReM members only). Each entry carries a **CReM Project ID** of the form
`YY_MM_DD_name`; paper repositories list the IDs they cover, so code and dataset
record point at each other.

## Working with us

- **Need analysis?** [Submit a data request](https://forms.gle/khxt2F6NDrFoWxut9).
- **Publishing?** Start the code repository from
  [paper-template](https://github.com/CReM-BU/paper-template) when you start the
  analysis, not when the reviews come back.
- **Reusing our code?** Cite the paper, and the archived release DOI where one exists.

<sub>Center for Regenerative Medicine · Boston University Chobanian & Avedisian School of Medicine</sub>
