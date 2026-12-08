https://github.com/galaxyproject/galaxy-hub/tree/main/content/news/2026/2026-12-12-year-end-tools-sig---
title: "2026 in Review: Year End Achievements of the Galaxy Tool Developers SIG"
date: "2026-12-08"
tease: "Our first full year as the Galaxy Tool Developers SIG: 100+ new tools, smoother IUC reviews, a new IUC website, a tool request form and the 2nd Galaxy Tool Development Workshop. Here is what we did together in 2026."
hide_tease: false
tags:
  - tools
  - year-in-review
  - community
  - sig
  - training
subsites: [global, eu]
main_subsite: eu
contributions:
  authorship:
    - SaimMomin12
  funding:
    - deNBI
    - mwk
    - helmholtz-ufz
    - elixir-europe
---

A year ago, a small group of tool wrappers meeting every other week in Freiburg decided to open their doors. The idea, first raised at the [European Galaxy Days 2025](https://galaxyproject.org/news/2025-10-15-egd2025/), was simple: tool development in Galaxy should not depend on a handful of IUC members. So we formed the [**Galaxy Tool Developers Special Interest Group (SIG)**](https://galaxyproject.org/community/sig/tool-developers/), set up a [GitHub project board](https://github.com/orgs/galaxyproject/projects/81), and invited anyone who builds, maintains or reviews Galaxy tools to join us.

2026 was our first full year. Here is what we did together.

## The year in numbers

- **21 fruitful sessions of knowledge sharing** held, every 2nd and 4th Wednesday at 15:00 CET/CEST.
- **More than 100 new tools and tool suites** reported in our IUC round-ups, from single-cell and spatial omics to pangenomics, microbiome research and the digital humanities.
- **More than 250 tool updates**, not counting the many routine version bumps handled by the Planemo autoupdate bot.
- **The 2nd Galaxy Tool Development Workshop**, three days of intense hands-on training in Freiburg, with remote participation for the first time.

## Making contributions easier to review

The [IUC repository](https://github.com/galaxyproject/tools-iuc) is where most community tools live, and it keeps growing. A large part of our work this year went into making it easier for contributors to get their pull requests seen and merged.

- **A project board that runs itself.** In June, our GitHub board gained automation, including a GitHub Action that labels pull requests as `ready-for-review`. In November this became *ready-for-review 2.0* ([tools-iuc#8966](https://github.com/galaxyproject/tools-iuc/pull/8966)): a reviewer's response now removes the label, "changes requested" moves the PR back to *In progress* on the board, and commenting "please review" pings earlier reviewers again, once per round.

- **A label for autoupdate PRs** ([tools-iuc#8825](https://github.com/galaxyproject/tools-iuc/pull/8825)), so bot-generated updates are easy to tell apart from human contributions.

- **A more reliable autoupdate bot.** Without conda, the Planemo autoupdate relied on a fuzzy package search that missed short, mixed-case or line-wrapped package names, causing 24 tools-iuc repositories to fail on every bot run. [@arash77](https://github.com/arash77)'s fix ([planemo#1786](https://github.com/galaxyproject/planemo/pull/1786)) switched to an exact, case-insensitive lookup per channel that also skips broken builds.

- **Clearer rules.** [@wm75](https://github.com/wm75) updated the IUC contributing guidelines ([tools-iuc#8308](https://github.com/galaxyproject/tools-iuc/pull/8308)), and a best-practices update was proposed for the [IUC standards](https://github.com/galaxy-iuc/standards/pull/92). We also kept chipping away at legacy `.lint_skip` files and linter warnings.

- **A shared home for test data.** Large test files are a common issue for tool developers. After discussions that started in the SIG's early meetings, [@nilchia](https://github.com/nilchia) added guidance to the IUC best practices on sharing test data through the **Galaxy Tool Developers community on Zenodo** ([standards#80](https://github.com/galaxy-iuc/standards/pull/80), merged in July). It covers uploading new data or adding existing records to the community, keeping the original license and noting provenance for derived data, and adding keywords so the data is easy to find.

## Cleaning up the IUC
 
A healthy tool repository is not only about adding new tools. This year we put a lot of effort into the wrappers we already have.
 
- **Goodbye, `.lint_skip`.** For years, many older tools carried `.lint_skip` files that let them bypass linter checks. Through **hundreds of pull requests**, we fixed the underlying problems and removed these files, so that more and more of the IUC now follows the same standards as newly contributed tools.

- **Fewer weekly test failures.** The IUC runs tests on all its tools every week, and a number of older wrappers failed again and again. We started working through this list, fixing outdated tests, dependencies and wrappers, so that the weekly run becomes a reliable signal again and real problems stand out. This work continues into 2027.


## A home page for the IUC

Thanks to [@bgruening](https://github.com/bgruening), the IUC now has its own website: https://iuc.galaxyproject.org. It brings together statistics on the repository and a contributors page that recognises the people behind the tools. The SIG spent several meetings discussing how to make the contributors tab fairer and more useful, and the site went live in November.

## Listening to users: the New Tool Request form

What should we wrap next? Users can now tell us directly. With a new [**Tool Request form**](https://iuc.galaxyproject.org/request/): each request becomes a GitHub issue with the *New Tool Request* label in the IUC repository, where it can be discussed and prioritised. Long-standing requests, such as tools for the digital humanities community, got renewed attention as a result.

## Tools, tools, tools

The heart of the SIG is the tools themselves. Every meeting ended with a round-up of new tools and updates merged into the IUC. A few highlights from 2026:

- **Single-cell and spatial omics:** the SpatialData tool suite, Squidpy, SOPA, CellTypist, LIANA+, DoubletFinder, scDblFinder, the SingleCellExperiment /scater family, plus major updates to Scanpy and the AnnData suite.
- **Microbiome and metagenomics:** the Sourmash suite (with MultiQC plugins), the MGnify pipelines toolkit, the SameStr suite, MetaCoAG, QIIME SIDLE, and decontamination tools such as KneadData and Deacon.
- **Pangenomics and comparative genomics:** PGGB, smoothxg, GFAffix, the IMPG suite, HAL tools, UCSC chain tools and PIRATE.
- **Phylogenetics and protein structure:** EPA-ng, GAPPA, ClipKIT, Mashtree, Foldtree and FoldMason.
- **Long reads and assembly:** myloasm, savont, SKESA, TIDDIT and SURVIVOR.
- **Beyond the life sciences:** VADER sentiment analysis, page dewarping, image deskewing and geocoding tools for the digital humanities.

Well-used tools such as SPAdes, IQ-TREE, MultiQC, BUSCO, GATK4, Freyja, NCBI Datasets, StringTie and DESeq2 also received substantial updates during the year.

## Learning and sharing

Our meetings are also a place to learn from each other. Highlights included:
- **A dedicated GTN tutorial on Data Managers.** Reference data was a recurring topic in our meetings, and a short talk by [@wm75](https://github.com/wm75) on data managers and data tables was among the SIG's first sessions. In October, [@wm75](https://github.com/wm75) published [Understanding Galaxy Data Managers](https://training.galaxyproject.org/training-material/topics/dev/tutorials/data-manager-architecture/tutorial.html), reviewed by [@bernt-matthias](https://github.com/bernt-matthias) and [@paulzierep](https://github.com/paulzierep). It explains how data managers automate the preparation of reference data, how their components talk to Galaxy, and how to test them.

- **Using LLMs for Galaxy tool development**, a talk by [@dannon](https://github.com/dannon) in April.

- **Planemo monitor and multi-package containers**, presented by [@bernt-matthias](https://github.com/bernt-matthias) in February.

- **Takeaways from GCC2026**, including ongoing work on AI-assisted tool wrapping and tool-refactoring helpers that could be integrated into Planemo.
- Recurring technical discussions on **Interactive Tools** (moving them to a dedicated repository, versioning, Napari performance and security, GPU-enabled tools such as an OpenFold3 wrapper), **reference data and data managers**, and shared data table schemas.

As AI tools become part of everyday development, we also started a community discussion on **how AI-generated pull requests should be reviewed** in the IUC.

## Events

### The 2nd Galaxy Tool Development Workshop

The biggest event of our year was the **[2nd Galaxy Tool Development Workshop](https://galaxyproject.org/news/2026-10-20-tool-dev-workshop-outcomes/)**, held from 7 to 9 October 2026 at the Department of Computer Science, University of Freiburg, right after the [ESG4Stars](https://gxy.io/esg4stars) Kickoff meeting. Organised by the [IUC](/iuc/) and the Tool Developers SIG, it was announced via the Galaxy Hub, [de.NBI](https://www.denbi.de/training-courses-2026/2133-galaxy-tool-development-workshop), the [GTN events page](https://training.galaxyproject.org/training-material/events/2026-10-07-tool-development-training.html) and ELIXIR channels.

The idea was born in the SIG in July. Over the summer we agreed on the agenda, recruited trainers from the group, and prepared a prerequisites guide. For the first time, participants could also **join remotely**.

Participants valued the supportive instructors, the practical approach and the prerequisites guide. They also gave us clear ideas for next time. We will use this feedback for future editions, and SIG members are already supporting a tool development session at an upcoming [deNBI German hackathon](https://www.denbi.de/de-nbi-events/2051-5th-biohackathon-germany).


### Hackathons and community events

SIG members took part in the [microGalaxy hackathon](https://galaxyproject.org/news/2026-09-22-microgalaxy-hackathon/ this autumn, where updating outdated tools was the whole point. Earlier in the year we also collected CoFest ideas for GCC2026, from an IUC cleanup hackathon to migrating Interactive Tools into a dedicated repository.

## A growing community

The SIG started with a handful of regulars and grew steadily through the year. We welcomed contributors from the **single-cell community**, the **Earth system community** (who brought their first tools towards the IUC), and the **digital humanities**. 

A big thank you to everyone who attended, reviewed, wrapped or simply asked a good question this year, including [@SaimMomin12](https://github.com/SaimMomin12), [@bernt-matthias](https://github.com/bernt-matthias), [@nilchia](https://github.com/nilchia), [@RZ9082](https://github.com/RZ9082), [@pavanvidem](https://github.com/pavanvidem), [@paulzierep](https://github.com/paulzierep), Michaela, [@wm75](https://github.com/wm75), [@bgruening](https://github.com/bgruening), [@arash77](https://github.com/arash77), [@B0r1sD](https://github.com/B0r1sD), [@kevinrue](https://github.com/kevinrue), [@mvdbeek](https://github.com/mvdbeek), [@kostrykin](https://github.com/kostrykin) and many more.

## Looking ahead to 2027

There is plenty on our list for next year:

- **A tool development track at the Galaxy Training Academy 2027**: We are reviewing the existing GTN material and drafting a learning path, from Tool XML basics and testing to data managers, Interactive Tools and Bioconda recipes. 

- **Faster reviews.** Ideas include assigning pull requests to a list of active reviewers, domain-specific reviewers, and extending the maintainers field in `.shed.yml`.

- **More visibility for new tools.** We are planning to draft a regular "tool letter" for the Galaxy Hub that highlights new tools and updates, and we are considering an IUC changelog similar to the IWC's.

- **Continued discussions** on Interactive Tools, reference data and best practices for AI-assisted tool development.

## Join us

Whether you have wrapped dozens of tools or are curious about writing your first one, you are welcome. We meet on the **2nd and 4th Wednesday of each month at 15:00 CET/CEST**. Find out more on the [SIG page](https://galaxyproject.org/community/sig/tool-developers/), the [GitHub project board](https://github.com/orgs/galaxyproject/projects/81), the [tools-iuc repository](https://github.com/galaxyproject/tools-iuc) and the [IUC website](https://iuc.galaxyproject.org).

Here's to another year of great Galaxy tools!
