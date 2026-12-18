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

Transcriptome-based drug-response prediction models associations between gene expression and pharmacological sensitivity in cancer cell lines. These associations can support compound prioritisation and the identification of candidate response biomarkers. [CellHit](https://doi.org/10.1038/s41467-025-56827-5) uses XGBoost regression models trained on drug-sensitivity measurements from the Genomics of Drug Sensitivity in Cancer (GDSC) and PRISM resources. It incorporates Celligner alignment of cell-line and tumour transcriptomes to support prediction in patient-derived expression profiles. Translation of these predictions to treatment selection requires clinical validation.

Using datasets from this study, the [Galaxy workflow](https://usegalaxy.eu/workflows/invocations/a979c1c5b1f22036) evaluates **camptothecin response prediction** from gene expression. The analysis integrates expression profiles and measured responses, selects 200 gene features, and applies the TabICL v2 tabular foundation model for regression. Galaxy records the preprocessing operations, model parameters, and dataset provenance within the workflow execution.

## Datasets: expression profiles and drug responses

The analysis combines two prepared tables and a short header file:

| Input | Contents and role |
| --- | --- |
| `features_celligner_ccle.tsv.gz` | A cell-line expression feature table with 1,450 samples and 18,174 gene features, plus a sample identifier column. These values are the predictors. |
| `gdsc_responses_long.tsv.gz` | A drug-response table containing drug identifiers and names, response values (`Y`), sample identifiers, and cancer annotations. The workflow uses the response as its regression target. |
| `Pasted Entry` | A two-column header, `sample_id` and `LN_IC50`, used to label the aggregated response table. |

The expression file contains CCLE features prepared with Celligner; the response file contains GDSC drug-sensitivity measurements. For background on these resources, see [Celligner on DepMap](https://depmap.org/portal/celligner/) and [Genomics of Drug Sensitivity in Cancer](https://www.cancerrxgene.org/).

The workflow filters the response table to **DrugID 1003 (camptothecin)**, averages response values for each `sample_id`, and joins them to the expression profiles using that identifier. It removes identifier columns before modelling, leaving gene expression as input and `LN_IC50` as the target. 
This target represents the natural logarithm of the half-maximal inhibitory concentration: lower values indicate greater sensitivity to the drug.

## Feature selection before prediction

The joined table is split into **75% training data and 25% test data**, with random seed **42**. Feature selection then runs on the training partition using Galaxy's **SelectKBest** tool with the **`f_regression`** scoring function, retaining **200 genes** from the original 18,174 features.

The `f_regression` function computes a univariate F-statistic for the linear association between each gene feature and the response. The 200 highest-scoring features are retained, and the corresponding columns are extracted from the test partition. This procedure reduces input dimensionality without explicitly evaluating gene–gene interactions. Restricting feature ranking to the training partition prevents test-response information from influencing feature selection.

## TabICL v2 regression

[TabICL v2](https://doi.org/10.48550/arXiv.2602.11139) supports both classification and regression through in-context learning. The pretrained model conditions predictions for unobserved samples on labelled training examples supplied as context, without dataset-specific optimisation of its neural network weights.

The [previous TabICL news item](https://galaxyproject.org/news/2026-10-14-tabicl/) demonstrated cancer-type classification from gene expression. This example extends the application to a continuous outcome: drug response. The Galaxy TabICL tool, version `2.2.0+galaxy0`, uses the pretrained **`tabicl-regressor-v2-20260212.ckpt`** checkpoint. The invocation also requests a SHAP beeswarm plot explaining predictions for up to 10 samples.

## Results and interpretation

The following figures compare measured and predicted drug responses for **172 held-out cell lines**. The reported figure annotations are consistent with the metrics from the earlier completed run described below.

### Measured versus predicted drug response

![Scatter plot of measured versus predicted LN_IC50 for 172 test samples, with a dashed line marking perfect predictions.](./images/true-vs-predicted.png)

Each point represents a cell line, with measured `LN_IC50` on the horizontal axis and predicted `LN_IC50` on the vertical axis. The dashed identity line (`y = x`) represents exact agreement. Positive vertical deviations indicate overestimation of `LN_IC50` and therefore underestimation of drug sensitivity; negative deviations indicate the converse.

Measured and predicted responses exhibit a positive association (Pearson **r = 0.674**; Spearman **ρ = 0.671**), indicating partial recovery of both response magnitude and relative ordering across cell lines. Nevertheless, substantial deviations from the identity line remain. The predicted response range is narrower than the measured range, with underestimation particularly apparent at high measured `LN_IC50`. The figure reports a mean absolute error (**MAE**) of **1.07** and a root mean squared error (**RMSE**) of **1.33**, both in `LN_IC50` units. RMSE assigns greater weight to large residuals than MAE.

### Joint density of measured and predicted responses

![Kernel density contours of measured versus predicted LN_IC50, with yellow indicating the highest concentration of test samples and a dashed diagonal marking perfect agreement.](./images/true-vs-predicted-kde-density-contours.png)

The two-dimensional kernel density estimate (KDE) provides a smoothed representation of the joint distribution of measured and predicted responses. Yellow regions denote higher estimated density, whereas purple regions denote lower density. The principal density maximum occurs at measured `LN_IC50` values of approximately **−3 to −2** and predicted values near **−2**.

The positive orientation of the density contours is consistent with the association observed in the scatter plot. Their displacement and dispersion relative to the identity line indicate systematic and sample-specific discrepancies between measured and predicted responses. The distribution also illustrates compression of the predicted response range. These contours represent estimated sample density and do not quantify predictive uncertainty or confidence intervals.

### Test metrics

The [test metrics](https://usegalaxy.eu/api/datasets/40160950115d555e705afa158ba0ec39/display) report:

| Metric | Earlier completed run |
| --- | ---: |
| R² | 0.4273 |
| Pearson correlation (r) | 0.674 |
| Spearman correlation (ρ) | 0.671 |
| Root mean squared error (RMSE) | 1.3324 |
| Test samples in the prediction table | 172 |

For the earlier run, **R² = 0.4273** corresponds to an approximately **42.7% reduction in squared prediction error** relative to assigning every test sample the mean measured response of the test set. The RMSE of **1.3324** quantifies error on the logarithmic response scale. These statistics describe the earlier completed run and should not be attributed to the linked invocation without verification of its own outputs.

The analysis demonstrates the application of feature selection and a pretrained tabular regression model to transcriptomic prediction of drug response. Evaluation on a single held-out partition does not establish robustness across alternative data splits, independent cohorts, or experimental conditions. Repeated evaluation, comparison with baseline regression models, and external validation are required to assess generalisability. Associations identified by feature selection or model explanations do not establish causal determinants of drug sensitivity.

The [workflow invocation](https://usegalaxy.eu/workflows/invocations/a979c1c5b1f22036) provides access to the analysis steps and outputs. The [TabICL tool on Galaxy Europe](https://usegalaxy.eu/?tool_id=tabicl) supports application of this approach to additional tabular datasets.
