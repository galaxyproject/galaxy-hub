---
title: "Galaxy in the ELIXIR Biodiversity, Food Security and Pathogens 2027–2028 work plan"
date: "2026-12-07"
tease: "The ELIXIR Board has approved the BFSP 2027–2028 work plan. Galaxy Europe leads the workflow work package activity and contributes to community resource catalogues and eDNA data FAIRification."
tags: [elixir, eu, freiburg, biodiversity, workflows, training, fair]
subsites: [global, eu, freiburg]
main_subsite: eu
contributions:
  authorship:
    - paulzierep
  funding:
    - elixir-europe
    - elixir-de
    - deNBI
    - uni-freiburg
---

The ELIXIR Board approved the **ELIXIR Biodiversity, Food Security and Pathogens (BFSP) 2027–2028 work plan** in November 2026, and it is now [published on Zenodo](https://zenodo.org/records/24536551). The two-year Commissioned Service brings together more than 30 institutions across ELIXIR Nodes, plus external partners including GBIF, the University of Bern, Pennsylvania State University and the University of Colorado Colorado Springs. Its goal is to make biodiversity, agricultural and pathogen data and services easier to find, connect and analyse.

Galaxy plays a clear role in this plan. The abstract itself states that the project will "develop and standardise reproducible analytical workflows, [and] promote their adoption through platforms such as Galaxy and WorkflowHub". The Galaxy Europe team at the University of Freiburg (ELIXIR-DE) leads that effort and contributes to two more work packages.

## The work plan at a glance

The plan has five work packages:

| WP | Topic | Lead |
|----|-------|------|
| WP1 | Management and strategic coordination | CH-SIB, FR-INRAE, GR-HCMR |
| WP2 | Federating resources and services | FR-CNRS |
| WP3 | FAIR data | DE-FZJ |
| WP4 | Analysis | UK-ROTH |
| WP5 | Standards | EMBL-EBI |

## WP4: FAIR workflows built and deployed with Galaxy

Galaxy Europe (DE-ALU) leads **WP4 Activity 1: FAIRification of analytical workflows to enhance usability and standardised use**. The activity aims to set a reusable blueprint for FAIR workflows across BFSP domains, and it is built on the Galaxy ecosystem:

- **A flagship eukaryote metabarcoding workflow.** It is developed in Galaxy together with WP3 and LifeWatch ERIC, draws on ideas from other workflow systems such as nf-core, and integrates reference resources such as iBOL, GlobalFungi and UNITE.
- **Publication through the [Intergalactic Workflow Commission (IWC)](https://iwc.galaxyproject.org/) and [WorkflowHub](https://workflowhub.eu/).** Workflows are reviewed, tested and versioned there, so they can be run with one click on any public Galaxy server.
- **Automated tool deployments across several Galaxy servers.** The tools a workflow needs will be available on several public Galaxy servers, not only usegalaxy.eu.
- **Training material in the [Galaxy Training Network (GTN)](https://training.galaxyproject.org/)**, registered in [TeSS](https://tess.elixir-europe.org/), so researchers can learn the workflows step by step.
- **One or two community hackathons** on FAIR workflow development covering Galaxy and Nextflow (milestone M4.1, coordinated by ELIXIR Norway).
- **Pangenomics as the next case.** The same approach will be applied to other workflows, such as eukaryotic pangenome analysis based on the E-PAN initiative.

The main output, **D4.1: Published workflow(s) in IWC and WorkflowHub, including training material for FAIRification in GTN and TeSS**, is the responsibility of Freiburg.

The activity brings together Galaxy contributors from several countries: the Freiburg team (Paul Zierep, Mina Hojat Ansari, Rand Zoabi, Saim Momin and Santino Faack), Bérénice Batut (ELIXIR France), Marius van den Beek (Pennsylvania State University, Galaxy core team), and partners from France, Greece, Italy, Norway, Slovenia, the UK and the US.

## WP2: Community resource catalogues

In **WP2 Activity 2**, Alireza Heidari and Paul Zierep from Freiburg join Galaxy colleagues from ELIXIR France (Bérénice Batut and Anthony Bretaudeau) and partners led by Erasmus MC to develop **Community Resource Catalogues (CoReCas)**. A CoReCa is a single interactive website that collects a community's tools, workflows and training materials. The first one is the Microbiome Community prototype, MiCoReCa (Ashokan et al., 2025). It is built on the ELIXIR Research Software Ecosystem and connects bio.tools, WorkflowHub and TeSS.

Freiburg is responsible for **milestone M2.2.2: a configurable web interface generated from the catalogue information collected in the Research Software Ecosystem**. The activity will also produce guidelines and training so other communities, starting with Biodiversity, can build their own catalogues.

<!-- EDITOR NOTE: if we want to, add one sentence here on how this builds on the Galaxy Codex / microGalaxy tool catalogue work. The work plan itself does not mention Codex, so keep it framed as our background. Please also add a link for the MiCoReCa paper (Ashokan et al., 2025). -->

## WP3: From the field to FAIR eDNA data

Galaxy Europe also takes part in **WP3 Activity 2: FAIRification of biodiversity and environmental genomics data**, led by CSC Finland. The activity sets requirements for moving environmental DNA (eDNA) data "from field to data publication" and for identifying species with reference libraries such as iBOL and UNITE. It aligns with GBIF, TDWG, FAIRe and iBOL standards and includes workshops with the biodiversity and ecology research community. Where possible, the resulting workflows will be submitted to WorkflowHub (milestone M3.3). This links directly to the Galaxy metabarcoding work in WP4.

## Further connections to Galaxy

- **WP5** will extend the [EDAM ontology](https://edamontology.org/) to cover pathogen–host interactions, biodiversity, plant science and agriculture, and apply the new terms in bio.tools, WorkflowHub and TeSS. Galaxy tools and workflows are annotated with EDAM terms and bio.tools identifiers, so better coverage will make BFSP-relevant Galaxy resources easier to find.
- **WP4 Activity 2** (led by Rothamsted Research) will connect pathogen–host knowledge bases into knowledge graphs exposed through APIs and Model Context Protocol (MCP) services, and will produce guidelines for FAIR agentic workflows. The Galaxy community is also exploring this area.

## Get involved

The work plan runs from 2027 to 2028. If you develop tools or workflows for metabarcoding, eDNA, pangenomics or other biodiversity, food security and pathogen analyses, we would like to work with you, whether by contributing to the IWC, joining the planned hackathons, or helping write GTN tutorials. Contact us through the [Galaxy Europe Matrix channel](https://matrix.to/#/#usegalaxy-eu_Lobby:gitter.im) or the [microGalaxy community](/community/sig/microbial/).

**Read the full work plan:** Manousaki T., Pommier C., Waterhouse R., Chua P., Maccallum P., Heil K. F. (2026). *ELIXIR Biodiversity, Food Security and Pathogens 2027–2028 Work Plan*. Zenodo. [https://zenodo.org/records/24536551](https://zenodo.org/records/24536551)
