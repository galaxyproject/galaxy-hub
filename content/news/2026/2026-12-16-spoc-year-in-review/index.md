---
title: "🚀 2026: A SPOC Odyssey 🌌"
date: "2026-12-16"
tease: "Another orbit complete: SPOC charted new territory with the SPICA workflow, Galaxy’s first Xenium and Visium tutorials, FAIR routes to Bioconductor and nf-core, and a benchmark-building BioHackathon. Buckle up, SPOC-nauts! 🖖🏾"
tags: [community, single-cell, spatial-omics, training, hackathon, year-in-review]
subsites: [all]
main_subsite: global
draft: true
contributions:
  authorship:
    - pavanvidem
    - spoc
  funding:
    - spatial2galaxy
    - deNBI
    - mwk
    - elixir-europe
---

Space: the final frontier. Or, if you’re doing spatial transcriptomics, the whole point. In 2026, the [Galaxy Single-cell & sPatial Omics Community of Practice (SPOC)](/community/sig/singlecell/) spent much of the year mapping where everything was: where genes are expressed in tissue, where to find the right tools, and how to move a workflow between platforms without losing it in space. Here’s what we found on this orbit around the Sun. 🖖🏾

## 🌌 There’s no Galaxy without space

ELIXIR’s [Spatial2Galaxy service](https://elixir-europe.org/how-we-work/scientific-programme/science/cmr/spatial2) wrapped up this year, leaving the [Spatial2Galaxy portal](https://spatialomics.usegalaxy.eu/) stocked with new tools, workflows, and tutorials. The mission ended; the landing site is open.

Spica is the brightest star in Virgo. Our [SPICA workflow](https://workflowhub.eu/workflows/2174) is a different kind of guide star, taking spatial data from quality control and clustering through spatial statistics, cell-type annotation, and cell–cell communication. The streamlined WorkflowHub version starts from a SpatialData object, with cell segmentation already handled upstream.

SPICA also inspired the GTN’s [first two spatial transcriptomics tutorials](https://training.galaxyproject.org/training-material/news/2026/12/07/spatial-transcriptomics.html), both led by Khaled Jum’ah: [Xenium melanoma](https://training.galaxyproject.org/training-material/topics/single-cell/tutorials/spatial-melanoma-SPICA/tutorial.html) and [Visium breast cancer](https://training.galaxyproject.org/training-material/topics/single-cell/tutorials/spatial-breast-cancer-tme-SPICA/tutorial.html). No telescope required.

## 🔭 A wider field of view

Galaxy now offers **more than 150 single-cell and spatial omics tools**, spanning the Python (Scanpy) and R (Seurat, Bioconductor) ecosystems and supporting AnnData, MuData, SingleCellExperiment, Seurat, and SpatialData. Interactive visualization options include [BellaVista](/news/2025-04-26-bellavista-it/), which overlays transcripts and cell boundaries on tissue images; [CELLxGENE-VIP](/news/2025-02-13-cellxgene-vip/), for exploring single-cell, spatial, and multiome data; [spatialdata-napari](https://spatialdata.scverse.org/projects/napari/en/latest/), for exploring and annotating SpatialData objects in napari; and [easy_vitessce](https://vitessce.github.io/easy_vitessce/), which turns Scanpy and SpatialData plots into interactive Vitessce views.

The [GTN’s Single Cell community page](https://training.galaxyproject.org/training-material/topics/single-cell/community.html) lists **3 tutorials, 6 workflows, 2 events, and 2 news posts** for 2026. Besides the spatial pair, there’s a new [batch correction and integration tutorial](https://training.galaxyproject.org/training-material/topics/single-cell/tutorials/scrna_batch_correction/tutorial.html) with both Seurat and Scanpy routes. And this year’s [GalaxyLabs paper](https://training.galaxyproject.org/training-material/news/2026/06/16/galaxy_labs.html) shows how SPOC helped turn server-specific subdomains into one community-curated lab that any server can host.

## 🛰️ Docking with BioFAIR

September’s [BioFAIR Data to Discovery training and CoFest](/news/2026-09-24-biofair-cofest/) brought Galaxy, Bioconductor, and nf-core together at The Open University in Milton Keynes and online. While Marisa Loach guided learners through single-cell analysis, Kevin Rue-Albrecht and the Pathfinder team tested [BiocJobs](https://blog.bioconductor.org/posts/2026-08-21-biojobs/): define a task once in a Bioconductor package, then generate a Galaxy tool or an nf-core module. The goal: fewer wrappers to maintain and more ways to reuse methods.

## 📡 Ground control: talks, posters, and hackathons

- **Freiburg, February:** At [Love Data Week](https://cdf.uni-freiburg.de/en/events/2026-02-09-love-data-week.html), Pavan Videm used single-cell GTN examples to show how training supports the entire data lifecycle, from planning to reuse.
- **Clermont-Ferrand, June:** At GCC2026, SPOC gave a flash talk. The [programme](/events/gcc2026/schedule/) featured a talk on FAIR single-cell workflows and training, plus posters on SPOC, spatial analysis, and BioFAIR. A [BoF](/events/gcc2026/bofs/) asked how Galaxy keeps pace with best practices, while the [CoFest CoDex team](/news/2026-07-20-gcc2026-cofest-outcomes/) filled gaps in SPOC resources and tutorial tags. Even a star chart needs a good legend.
- **Copenhagen, October:** At [scverse 2026](/news/2026-10-21-scverse-conference-2026/), Amirhossein Naghsh Nilchi presented a poster on Galaxy’s SpatialData tool suite and how it fits into the [Single-Cell Lab](https://singlecell.usegalaxy.eu/).
- **Göttingen, December:** At the [5th BioHackathon Germany](https://www.denbi.de/de-nbi-events/2051-5th-biohackathon-germany), SPOC contributors joined two of its thirteen projects. [SPADE](https://www.denbi.de/de-nbi-events/2141-5th-biohackathon-germany-spatial-omics-packaging-and-data-exchange-spade) developed a spatial-omics RO-Crate profile aligned with REMBI and MIFA, and **WP4** brought BioImage Archive submission into Galaxy as a prototype. The [OpenProblems.Bio × SpaceHack 5.0](https://www.denbi.de/de-nbi-events/2143-5th-biohackathon-germany-openproblems-bio-x-spacehack-5-0-multi-modal-spatial-benchmarking-and-fair-data-standards) project (task 7) ported existing spatial benchmarks and built new ones, from niche detection and cell–cell communication to cell segmentation evaluation and FAIR dataset loaders.

## 📊 2026 by the numbers

| 2026 in numbers | Count |
|---|---:|
| Newly written single-cell & spatial omics tools in 2026 | 58 |
| Existing tools updated in 2026 | 52 |
| GTN Single Cell tutorials added in 2026 | 3 |
| GTN Single Cell workflows added in 2026 | 6 |

*Tools with shed categories as “Single Cell” or “Spatial Omics” in the [bgruening/galaxytools](https://github.com/bgruening/galaxytools) and [galaxyproject/tools-iuc](https://github.com/galaxyproject/tools-iuc) repositories.*

## 🖖🏾 Hailing frequencies open for 2027

Next year’s star chart already includes GTN tutorials for MERSCOPE data and an R-based Xenium analysis, plus the [BioFAIR Workflow Interoperability Sprint](/events/2027-02-04-biofair-workflow-interoperability-sprint/), which will put BiocJobs through its paces across more methods and platforms.

Thank you to everyone who wrote a tutorial, wrapped a tool, tested a workflow, taught a workshop, or told us where they got stuck. If you have data that doesn’t fit the tutorials, a tool you wish Galaxy had, or a workflow others should try, [join a SPOC meeting](/community/sig/singlecell/) or [say hello in our chat room](https://matrix.to/#/#spoc3:matrix.org). First-time explorers are welcome on the bridge.

Live long and prosper, SPOC-nauts! ✨

*From the flight archives: [2023’s year in review](/news/2023-12-23-galaxy-sc-2023-in-review/) and [2024’s recap](https://training.galaxyproject.org/training-material/news/2024/12/18/spoc.html).*
