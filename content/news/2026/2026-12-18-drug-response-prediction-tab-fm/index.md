---
subsites:
- eu
- freiburg
date: '2026-12-18'
title: Predicting drug response from gene expression with Tabular Foundation Model on Galaxy
tags: [tools, workflow]
tease: "Evaluation of transcriptome-based camptothecin-response prediction using feature selection and TabICL v2 on Galaxy Europe."
contributions:
  authorship:
    - anuprulez
  funding:
    - uni-freiburg
    - deNBI
---

## Introduction

Transcriptome-based drug-response prediction models associations between gene expression and pharmacological sensitivity in cancer cell lines. These models can support compound prioritisation and the identification of candidate response biomarkers. [CellHit](https://doi.org/10.1038/s41467-025-56827-5) is an interpretable framework that uses XGBoost regression models trained on drug-sensitivity measurements from the Genomics of Drug Sensitivity in Cancer (GDSC) and PRISM resources. CellHit incorporates Celligner alignment of cell-line and tumour transcriptomes to support prediction from patient-derived expression profiles. Clinical application of such predictions requires independent validation.

Using datasets from the CellHit study, this analysis evaluates camptothecin-response prediction from gene expression with the TabICL v2 tabular foundation model. The [Galaxy workflow](https://usegalaxy.eu/u/kumara/w/cellhit-drug-response-prediction) and its [invocation](https://usegalaxy.eu/workflows/invocations/8ce49110bce777d0) showcase data preparation, selection of 200 gene features, regression, and evaluation, with recorded analysis parameters and dataset provenance.

## Materials and methods

### Datasets and response variable

The analysis uses two prepared data tables and a header file:

| Input | Contents and role |
| --- | --- |
| `features_celligner_ccle.tsv.gz` | A cell-line expression feature table with 1,450 samples and 18,174 gene features, plus a sample identifier column. These values are the predictors. |
| `gdsc_responses_long.tsv.gz` | A drug-response table containing drug identifiers and names, response values (`Y`), sample identifiers, and cancer annotations. The workflow uses the response as its regression target. |
| `Pasted Entry` | A two-column header, `sample_id` and `LN_IC50`, used to label the aggregated response table. |

The expression file contains Cancer Cell Line Encyclopedia (CCLE) features prepared with Celligner; the response file contains GDSC drug-sensitivity measurements. For background on these resources, see [Celligner on DepMap](https://depmap.org/portal/celligner/) and [Genomics of Drug Sensitivity in Cancer](https://www.cancerrxgene.org/).

The response table is filtered to **DrugID 1003 (camptothecin)**. Response values are averaged within each `sample_id` and joined to the expression profiles by sample identifier. Identifier columns are excluded from the predictor matrix. The regression target, `LN_IC50`, represents the natural logarithm of the half-maximal inhibitory concentration (IC50); lower values indicate greater drug sensitivity.

### Data partitioning and feature selection

The joined table is split into **75% training data and 25% test data**, with random seed **42**. Feature selection then runs on the training partition using Galaxy's **SelectKBest** tool with the **`f_regression`** scoring function, retaining **200 genes** from the original 18,174 features. Higher the number of retained features, the greater the computational cost of regression and SHAP explanation. The workflow can be re-run with a different number of features to explore this trade-off.
The feature selection step is configured to use the training partition only, preventing test-response information from influencing feature selection. The same gene columns are extracted from the test partition for subsequent regression and evaluation.

The `f_regression` function computes a univariate F-statistic for the linear association between each gene feature and the response. The 200 highest-scoring features are retained, and the same gene columns are extracted from the test partition. This procedure reduces input dimensionality without explicitly evaluating interactions between genes. Restricting feature ranking to the training partition prevents test-response information from influencing feature selection.

### TabICL v2 regression and model explanation

[TabICL v2](https://doi.org/10.48550/arXiv.2602.11139) supports both classification and regression through in-context learning. The pretrained model conditions predictions for unobserved samples on labelled examples supplied as context, without dataset-specific optimisation of its neural network weights.

The [previous TabICL news item](https://galaxyproject.org/news/2026-10-14-tabicl/) demonstrated cancer-type classification from gene expression. The present analysis applies the regression model to a continuous drug-response endpoint. The Galaxy TabICL tool, version `2.2.0+galaxy0`, uses the pretrained **`tabicl-regressor-v2-20260212.ckpt`** checkpoint. The invocation also requests a SHAP beeswarm plot explaining predictions for up to 10 samples.

## Results and interpretation

The figures and summary statistics below describe an earlier completed run in the same Galaxy history, comprising **172 test samples**. They should be distinguished from outputs of the linked workflow invocation until the correspondence between runs has been verified.

### Regression performance

![Measured versus predicted LN_IC50 for 172 test samples; the dashed identity line indicates exact agreement.](./images/true-vs-predicted.png)

Each point represents a cell line, with measured `LN_IC50` on the horizontal axis and predicted `LN_IC50` on the vertical axis. The dashed identity line (`y = x`) represents exact agreement. Points above this line indicate overestimation of `LN_IC50` and therefore underestimation of drug sensitivity; points below the line indicate the converse.

Measured and predicted responses exhibit a positive association (Pearson r = 0.674; Spearman ρ = 0.671), indicating partial recovery of response magnitude and relative ordering across cell lines. The predicted response range is narrower than the measured range, with underestimation particularly apparent at high measured `LN_IC50`.

![Two-dimensional kernel density estimate of measured and predicted LN_IC50, with yellow indicating higher sample density and purple indicating lower density.](./images/true-vs-predicted-kde-density-contours.png)

The two-dimensional kernel density estimate (KDE) summarises the joint distribution of measured and predicted responses. The principal density maximum occurs at measured `LN_IC50` values of approximately −3 to −2 and predicted values near −2. The positive orientation of the contours is consistent with the association observed in the scatter plot, while their dispersion relative to the identity line illustrates inferior prediction.

The [test-metrics output](https://usegalaxy.eu/api/datasets/40160950115d555e705afa158ba0ec39/display) reports R² and RMSE; correlation coefficients and sample count are also displayed in the scatter plot.

| Metric | Earlier completed run |
| --- | ---: |
| Coefficient of determination (R²) | 0.427 |
| Pearson correlation (r) | 0.674 |
| Spearman rank correlation (ρ) | 0.671 |
| Root mean squared error (RMSE) | 1.33 |
| Number of test samples | 172 |

An R² of 0.427 corresponds to an approximately 42.7% reduction in the sum of squared prediction errors compared with a baseline that predicts the mean measured response of the test set for every sample. 
RMSE quantifies prediction error in `LN_IC50` units. The scatter plot additionally reports a mean absolute error (MAE) of 1.07; RMSE gives greater weight to large residuals than MAE.

### SHAP interpretation and SLFN11-associated camptothecin sensitivity

![SHAP beeswarm plot showing SLFN11 as the highest-ranked feature, with high expression contributing to lower predicted LN_IC50.](./images/shap-plot.png)

The SHAP (SHapley Additive exPlanations) beeswarm plot describes the contribution of individual gene features to the predicted drug response. Each row represents a gene, and each point represents an explained sample. Genes are ranked by their mean absolute SHAP value. Colour indicates the feature value, with blue representing low expression and pink representing high expression. Negative SHAP values decrease predicted `LN_IC50` relative to the reference prediction and therefore indicate a contribution towards greater predicted camptothecin sensitivity; positive values indicate the converse.

**SLFN11 is the highest-ranked feature in the displayed explanation subset.** High SLFN11 expression is associated with negative SHAP values, extending to approximately **−1.0**, whereas low expression is associated with positive values of approximately **+0.5 to +0.7**. The model thus associates increased SLFN11 expression with lower predicted `LN_IC50` and greater camptothecin sensitivity. Its larger attribution magnitudes relative to the other displayed genes identify SLFN11 as a dominant contributor to these predictions.

This pattern is consistent with published evidence of a strong association between **SLFN11 expression and camptothecin sensitivity**. [Zoppoli et al. (2012)](https://doi.org/10.1073/pnas.1205943109) reported a Pearson correlation of **r = 0.707** between SLFN11 expression and camptothecin activity in the NCI-60 panel. Their activity measure increases with sensitivity, so the positive correlation is consistent with the negative contribution to `LN_IC50` observed here. Experimental SLFN11 silencing also reduced camptothecin sensitivity ([Zoppoli et al., 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3443151/)). In Ewing sarcoma cells, SLFN11 knockdown increased the camptothecin IC50 from **10 to 75 nM**, providing independent functional evidence for this relationship ([Tang et al., 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4573368/)).

More recently, [Stanage et al. (2026), *RPA exhaustion activates SLFN11 to eliminate cells with heightened replication stress*](https://doi.org/10.1038/s41556-025-01852-1), published in *Nature Cell Biology*, identified replication protein A (RPA) exhaustion and exposure of single-stranded DNA as triggers of SLFN11 activation under heightened replication stress. In their eHAP cell model, camptothecin induced a strong SLFN11-dependent cell-death response (Fig. 6b and Extended Data Fig. 9c). These findings provide recent functional support for the relationship between SLFN11 and camptothecin sensitivity, consistent with the direction of the SHAP attribution observed here.

The SHAP analysis was configured to explain at most **10 samples**. The resulting feature ranking therefore characterises the explained subset and does not establish cohort-wide feature importance. SHAP values quantify contributions to model output; they do not provide an expression–response correlation coefficient, statistical significance, or evidence of causality in this dataset.

## Discussion and conclusions

This analysis demonstrates the use of feature selection and a pretrained tabular regression model for transcriptomic prediction of camptothecin response in cancer cell lines. The reported performance indicates a moderate association between measured and predicted responses, with substantial residual error and compression of the predicted response range. The prominent SLFN11 attribution is consistent with published experimental evidence linking this gene to camptothecin sensitivity.

Evaluation on a single training/test partition does not establish robustness across alternative partitions, independent cohorts, or experimental conditions. Repeated evaluation, comparison with baseline regression models, and external validation are needed to assess generalisability. The cell-line results do not establish predictive performance in patient tumours or clinical treatment response.

The workflow can also be adapted to other compounds represented in the response table, such as vinblastine or cisplatin, by selecting the corresponding drug identifier and repeating data preparation, feature selection, and evaluation. Predictive performance must be assessed separately for each compound.

The [workflow invocation](https://usegalaxy.eu/workflows/invocations/8ce49110bce777d0) provides access to analysis steps and outputs. The [TabICL tool on Galaxy Europe](https://usegalaxy.eu/?tool_id=tabicl) supports application of the model to additional tabular datasets.
