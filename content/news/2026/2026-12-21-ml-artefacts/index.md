---
subsites:
- eu
- freiburg
date: '2026-12-21'
title: 'Machine Learning in Galaxy: 2026 Achievements and Ongoing Development'
tags: [tools, workflow]
tease: "A technical review of pretrained models, Galaxy-ML modernisation, model interpretation and visualisation across scientific disciplines, with ongoing work on optimisation, protein foundation models and uncertainty estimation."
contributions:
  authorship:
    - anuprulez
    - IvoLeist
  funding:
    - uni-freiburg
    - deNBI
    - deKCD
    - ai4social
    - eu
---

## Overview

During 2026, machine learning development in Galaxy expanded access to pretrained tabular and biological sequence models, modernised the Galaxy-ML software stack, and improved model evaluation and interpretation. Together, these developments support analyses that connect data preparation, prediction, explanation and reusable workflows through the Galaxy interface.

This report reviews achievements documented in the linked announcements, software release and contributions, with implementation status checked on 18 December 2026. The original TabPFN integration from 2025 provides the starting point for this year's advances. The final section describes ongoing work and its technical objectives; those objectives do not imply released functionality or completed benchmarks.

## Pretrained models for tabular learning

### TabPFN: from initial integration to updated checkpoints

The [2025 TabPFN integration](https://galaxyproject.org/news/2025-02-12-tabpfn-in-galaxy/) established classification and regression through Galaxy, with GPU acceleration and evaluation plots when test labels are supplied. TabPFN uses a pretrained transformer and labelled training examples as context for prediction. This distinguishes routine inference from fine-tuning, which updates model weights.

In 2026, the [TabPFN update](https://galaxyproject.org/news/2026-04-28-tabpfn-v2-5/) brought v2.5 checkpoints to Galaxy tool version 7.0. Users can select task-specific models through the interface and provide training and test tables. Two biomedical workflows demonstrate the integration: splice-junction classification using 3-mer sequence encoding, and diabetes-status classification using clinical measurements. Both connect preprocessing, splitting, prediction and evaluation through confusion matrices and precision–recall plots. The update also documents the non-commercial terms of the supplied TabPFN models.

The achievement is a reproducible route from biomedical inputs to evaluated predictions using selectable pretrained checkpoints. The examples demonstrate applicability; they do not establish a general performance advantage across biomedical datasets.

### TabICL: gene-expression classification and explanations

The [TabICL v2 announcement](https://galaxyproject.org/news/2026-10-14-tabicl/) adds another pretrained tabular modelling option for classification and regression. Its cancer-classification example uses 216 platelet RNA-expression profiles from five cancer classes in GSE68086.

The 38-step workflow applies a stratified 75:25 split with seed 42, selects 500 genes using training data, normalises samples and predicts with tool version `2.2.0+galaxy0`. The classifier checkpoint is `tabicl-classifier-v2-20260212.ckpt`. On 54 held-out samples, it reports 66.67% accuracy, 66.89% balanced accuracy and a weighted F1 of 0.6628.

Confusion matrices and precision–recall curves expose differences between classes, while SHAP beeswarm plots describe feature contributions for up to 10 samples. These results concern one split of one dataset. The explanations describe model behaviour and do not establish causal genes or validated biomarkers.

## Biological sequence foundation models

The [DNA Foundation Model](https://usegalaxy.eu/?tool_id=dna_foundation_models) tool extends the work beyond tabular prediction by integrating DNABERT-2 for analysing genomic sequences. Integrated in October 2026, it provides two execution modes:

- **Embedding generation:** FASTA sequences are processed in batches to produce tabular sequence representations, with configurable CLS, mean or maximum pooling.
- **Supervised fine-tuning:** separate training, validation and test tables containing sequences and labels support classification or regression, using full fine-tuning or Low-Rank Adaptation (LoRA).

The tool exposes batch size, learning rate, epochs and other training controls. LoRA settings include rank, scaling, dropout and target modules. Outputs include evaluation metrics, predictions and trainer state, with an optional model archive. Optional attention visualisations provide another way to inspect sequence-model behaviour.

The implementation also addresses compatibility between the original model architecture and newer PyTorch environments through an updated MosaicBERT implementation. This contribution provides a concrete foundation for sequence representation learning and task adaptation within Galaxy.

![Layer wise attention](./images/bert1.png)

![Layer and attention head wise interactions](./images/bert2.png)

## Galaxy-ML package modernisation

[Galaxy-ML v0.11.0](https://github.com/goeckslab/Galaxy-ML/releases/tag/release_v0.11.0), published on 28 September 2026, updates the package to support Python 3.12 and newer dependencies. This is an infrastructure achievement: keeping the underlying package compatible with maintained scientific Python environments supports continued operation and development of the tools that depend on it.

The release should be understood as software modernisation. Its release notes do not claim new predictive performance or certify that every existing Galaxy wrapper has migrated to the updated package. Package releases, wrapper updates and server deployment remain distinct stages of delivery.

## XGBoost and comparative modelling

XGBoost integration forms part of Galaxy's broader machine learning offering, alongside scikit-learn and TensorFlow, as documented in the [2026 Galaxy Machine Learning SIG report](https://galaxyproject.org/news/2026-07-01-gcc-ml-2026/). It gives researchers access to gradient-boosted tree modelling alongside pretrained approaches such as TabPFN and TabICL.

This breadth supports comparative workflow design: a conventional estimator and a pretrained model can be evaluated against the same scientific question. Meaningful comparisons require consistent data partitions, preprocessing and metrics, with model selection confined to training and validation data. The cited material establishes XGBoost's place in the ecosystem but does not document a separate 2026 XGBoost release or a benchmark showing one model family consistently outperforming another.

## Visualisation, evaluation and interpretation

### Expanded interactive performance plots

The upgraded set of [ML classification tools](https://usegalaxy.eu/?tool_id=plotly_ml_performance_plots) and [ML regression](https://usegalaxy.eu/?tool_id=plotly_regression_performance_plots) tool upgrades machine learning plotting tools and their dependencies. It covers classification, regression and parallel-coordinate visualisations, with a drug-response workflow using CellHit data as an example.

The regression tool expands evaluation beyond a single actual-versus-predicted plot. Its outputs include parity and density plots, residual diagnostics, regression error characteristic curves, binned prediction calibration and errors across target ranges. A tabular metrics output includes R², MAE, RMSE, bias, Pearson correlation and Spearman correlation. These outputs let users inspect systematic errors and regions of weak performance alongside aggregate scores.

The changes also improve input validation and package plots into a Galaxy output collection. This makes evaluation artefacts easier to retain and inspect together with the predictions that produced them.

### SHAP feature contributions

The TabICL example demonstrates SHAP explanations within an executed Galaxy workflow. Performance plots answer how well a model predicts on evaluation data; SHAP addresses how input features contribute to the output being explained. Keeping both alongside the workflow provides a more informative analysis record than predictions alone. The sample limit and explained output must accompany interpretation, particularly for multiclass models. See the [TabICL workflow report](https://galaxyproject.org/news/2026-10-14-tabicl/) for the demonstrated configuration.

## Machine learning for Social Sciences and Digital Humanities

Machine learning development in Galaxy in 2026 also expanded beyond biomedical applications, 
supporting research in the Social Sciences and Digital Humanities.
These activities spearheaded by [Daniela Schneider](https://github.com/Sch-Da) in the course of the Horizon Europe project 
[AI4SOCIAL+](https://galaxyproject.org/news/2026-11-10-ai4social/) are supported on the technical
side by [Ivo Leist](https://github.com/ivoleist) and [Anup Kumar](https://github.com/anuprulez).

### Speech processing and phonetic analysis

The integration of [Montreal Forced Aligner and new-fave](https://galaxyproject.org/news/2026-12-03-mfa-new-fave/) 
provides access to pretrained acoustic models, speech alignment, model adaptation and phonetic feature extraction. 
Combined with [Praat as an interactive Galaxy Tool](https://usegalaxy.eu/?tool_id=interactive_tool_praat), these tools enable workflows that connect automated speech processing 
with manual validation.

The integration of [WhisperX](https://galaxyproject.org/news/2026-11-23-whisperx/) further extends Galaxy's speech 
processing capabilities through automatic speech recognition, speaker diarisation and word-level timestamps.

### Natural language processing and large language models

As presented in the [Digital Humanities SIG report from GCC 2026](https://galaxyproject.org/news/2026-06-30-gcc-ssh/), 
the integration of spaCy and Stanford Stanza expands Galaxy's multilingual natural language processing capabilities.
In addition, the integration of [LangChain Text Splitters](https://galaxyproject.org/news/2026-10-02-langchain-text-splitters/) 
provides configurable document preprocessing strategies for large language model applications, including retrieval-augmented generation (RAG).

### Optical character recognition

The [collaboration between DaSCH and Galaxy](https://galaxyproject.org/news/2026-02-03-da-sch/) 
demonstrates the application of multimodal language models to historical documents 
through a reproducible text recognition workflow. Ongoing development of the Kraken and Ketos tool suite 
focuses on improving neural text recognition, model training and adaptation, GPU acceleration, and the efficient 
processing of historical document collections.

## Ongoing work and stay tuned for 2027

The ongoing programme includes Optuna, protein foundation models, TabPFN fine-tuning, further TabICL development and conformal prediction. The objectives below describe the intended direction of that work. The supplied achievement sources do not establish release dates or completed validation for these capabilities.

| Work area | Technical objective | Evaluation needed before reporting completion |
| --- | --- | --- |
| Optuna integration | Make configurable hyperparameter optimisation available through Galaxy workflows, with recorded search spaces, objectives and trial results. | Reproducible studies, explicit compute budgets and evaluation that keeps the final test set outside the search. |
| Protein foundation models | Extend sequence workflows to protein embeddings and task adaptation. ProtBERT, ProtT5 and ESM are model families already identified in the community's development programme. | Consistent sequence-to-embedding outputs, resource assessment and task-specific tests using splits that account for sequence similarity. |
| TabPFN fine-tuning | Support adaptation of pretrained checkpoints to a target dataset, extending the existing inference workflow. | Comparison with the unchanged checkpoint, validation-based model selection and tracking of adapted weights and training settings. |
| Further TabICL development | Extend and evaluate the current integration across more datasets, task configurations and explanation settings. | Repeatable comparisons across splits, runtime and memory measurements, and clear recording of checkpoint versions. |
| Conformal prediction | Add prediction sets for classification and prediction intervals for regression at a chosen coverage level. | Separate calibration data and reporting of empirical coverage alongside set sizes or interval widths. |
| BioAIrepo integration | Add the BioAIrepo integration to enable seamless access to the repository's resources and tools. | Evaluation of the integration's usability and performance in real-world scenarios for sharing AI models and artefacts. |
| Skrub | Add the Skrub for data frame manipulation. | Useful for data preprocessing and feature engineering. |
| GTN tutorials | Add the GTN tutorials using above tools for workshops. | For GTA and GCC 2027 and beyond. |


Protein-model inference and fine-tuning were also highlighted in the [GCC 2026 ML community report](https://galaxyproject.org/news/2026-07-01-gcc-ml-2026/). The DNABERT-2 contribution provides an implemented sequence-model example from which related workflow patterns can be developed.

Conformal prediction would add uncertainty information to point predictions. Coverage claims need to state the calibration method and assumptions, including exchangeability where required; empirical assessment should examine whether coverage changes across relevant groups or under distribution shift.

Further priorities include broader biomedical benchmark workflows, reusable preprocessing, model and checkpoint provenance, resource-aware GPU execution, and clearer reporting of model limitations. These are development directions rather than additional completed achievements. Together with optimisation and adaptation, they define the next stage of work: making advanced modelling easier to configure, evaluate and reproduce within Galaxy.

## Acknowledgements

- Thanks to [Aerda Saliko](https://github.com/aerdasaliko) for working and integrating the DNABERT-2 foundation model.
- Thanks to [Arash Kadkhodaei](https://github.com/arash77) (Freiburg Galaxy team) for his big help with the LangChain text splitter.
- Additional thanks to the Galaxy-ML contributors, the Galaxy community and the Galaxy-ML SIG for their ongoing work and support. The development of machine learning capabilities in Galaxy is made possible through funding from [de.NBI](https://www.denbi.de/) and [University of Freiburg](https://www.uni-freiburg.de/).

