---
subsites:
- eu
- freiburg
date: '2026-12-18'
title: Predicting drug response from gene expression with TabICL on Galaxy
tags: [tools, workflow]
tease: "Combine cancer cell-line expression profiles, feature selection, and a tabular foundation model to explore drug-response prediction on Galaxy Europe."
contributions:
  authorship:
    - anuprulez
  funding:
    - uni-freiburg
    - deNBI
---


## Drug response prediction

Drug response prediction is an important application of machine learning in precision oncology, aiming to identify 
effective therapeutic compounds based on the molecular characteristics of cancer cells. By leveraging large-scale 
pharmacogenomic datasets, machine learning models can learn associations between gene expression profiles and 
drug sensitivity, facilitating drug prioritisation, biomarker discovery and drug repurposing. [CellHit](https://doi.org/10.1038/s41467-025-56827-5) is an interpretable machine learning framework that predicts cancer cell sensitivity to drugs using transcriptomic data. 
It employs XGBoost regression models trained on drug sensitivity data from the Genomics of Drug Sensitivity in Cancer (GDSC) and PRISM databases. Furthermore, CellHit uses Celligner to align cancer cell line and patient tumour transcriptomic profiles, enabling drug response prediction for individual patient samples. 
This approach demonstrates the potential of machine learning to support personalised cancer 
treatment and identify novel therapeutic opportunities, although further clinical validation 
is required. 

Utilising datasets from the above study, the [Galaxy workflow](https://usegalaxy.eu/workflows/invocations/a979c1c5b1f22036) explores the drug-response prediction for **Camptothecin**, 
combining expression profiles with measured drug responses, selecting 200 gene features, and applying the TabICL(v2) 
tabular foundation model. Galaxy brings the preparation, prediction, and evaluation steps together in a browser-based analysis with recorded parameters and dataset provenance.

## Datasets: expression profiles and drug responses

The analysis combines two prepared tables and a short header file:

| Input | Contents and role |
| --- | --- |
| `features_celligner_ccle.tsv.gz` | A cell-line expression feature table with 1,450 samples and 18,174 gene features, plus a sample identifier column. These values are the predictors. |
| `gdsc_responses_long.tsv.gz` | A drug-response table containing drug identifiers and names, response values (`Y`), sample identifiers, and cancer annotations. The workflow uses the response as its regression target. |
| `Pasted Entry` | A two-column header, `sample_id` and `LN_IC50`, used to label the aggregated response table. |

The expression file contains CCLE features prepared with Celligner; the response file contains GDSC drug-sensitivity measurements. For background on these resources, see [Celligner on DepMap](https://depmap.org/portal/celligner/) and [Genomics of Drug Sensitivity in Cancer](https://www.cancerrxgene.org/).

The workflow filters the response table to **DrugID 1003 (camptothecin)**, averages response values for each `sample_id`, and joins them to the expression profiles using that identifier. It removes identifier columns before modelling, leaving gene expression as input and `LN_IC50` as the target. 
This target represents the natural logarithm of the half-maximal inhibitory concentration: lower values indicate greater sensitivity to the drug

## Feature selection before prediction

The joined table is split into **75% training data and 25% test data**, with random seed **42**. Feature selection then runs on the training partition using Galaxy's **SelectKBest** tool with the **`f_regression`** scoring function, retaining **200 genes** from the original 18,174 features.

This method scores each gene's individual linear association with the continuous response and retains the highest-scoring features. It reduces the number of inputs substantially, but does not directly score interactions between genes. The workflow extracts the same selected gene columns from the test table and assembles the training and test tables with their response values. Selecting genes using only the training partition keeps test responses out of the feature-ranking step.

## TabICL: a foundation model for tables

[TabICL(v2)](https://doi.org/10.48550/arXiv.2602.11139) supports both classification and regression through in-context learning. A pretrained model uses labelled examples as context to predict outcomes for new rows, without requiring a separately trained neural network for each dataset.

Our [previous TabICL news item](https://galaxyproject.org/news/2026-10-14-tabicl/) demonstrated cancer-type classification from gene expression. This example extends the application to a continuous outcome: drug response. The Galaxy TabICL tool, version `2.2.0+galaxy0`, uses the pretrained **`tabicl-regressor-v2-20260212.ckpt`** checkpoint. The invocation also requests a SHAP beeswarm plot explaining predictions for up to 10 samples.

## Results and interpretation

Its downstream evaluation generates regression metrics and diagnostic plots comparing measured and predicted responses 
using true versus predicted values visualised as scatter and density plots. The workflow produces a table of predictions for the test partition, which can be downloaded for further analysis.

![True vs. predicted drug responses.](./images/true-vs-predicted.png)

![KDE density contours for true vs. predicted drug responses.](./images/true-vs-predicted-kde-density-contours.png)

The [test metrics](https://usegalaxy.eu/api/datasets/40160950115d555e705afa158ba0ec39/display) report:

| Metric | Earlier completed run |
| --- | ---: |
| R² | 0.427 |
| Pearson correlation | 0.674 |
| Spearman correlation | 0.671 |
| Root mean squared error (RMSE) | 1.33 |
| Test samples in the prediction table | 172 |

For that earlier run, R² indicates that the predictions account for approximately 43% of the variation in the held-out response values. RMSE measures prediction error in `LN_IC50` units, with lower values indicating smaller errors.

![SHAP values for the top features.](./images/shap-plot.png)

The workflow shows how Galaxy can connect high-dimensional expression data to drug-response regression using feature selection and a pretrained tabular model. Results from a single cell-line split describe performance within this dataset; testing independent data and comparing with baseline models would help establish how well the approach generalises.

Explore the [workflow invocation](https://usegalaxy.eu/workflows/invocations/a979c1c5b1f22036) to inspect its steps and outputs, or open [TabICL on Galaxy Europe](https://usegalaxy.eu/?tool_id=tabicl) to apply the tool to your own tables.

Moreover, other drugs such as Vinblastine or Cisplatin along with their respective response values available in the cancer cell line and response datasets can be analysed with using the same workflow, enabling broader drug-response prediction studies across different compounds.