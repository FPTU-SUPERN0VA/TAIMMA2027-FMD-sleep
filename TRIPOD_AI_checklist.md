# TRIPOD+AI checklist

Paper: *Explainable Machine Learning of Behavioural, Health and Socioeconomic Correlates of Frequent Mental Distress among U.S. Young Adults in BRFSS 2025* (TAIMMA 2027).

TRIPOD+AI: Collins et al., BMJ 2024;385:e078378. The study develops and internally evaluates (D) explanatory prediction models and evaluates them on held-out regions, states and earlier years (E). "Sec." refers to the paper's sections, "Supp." to the files in `supplementary/` in this repository and "NB" to the notebooks.

| Item | Topic | Where it is reported |
|---|---|---|
| 1 | Title | Title: explainable machine learning, U.S. young adults, frequent mental distress, BRFSS 2025 |
| 2 | Abstract | Abstract |
| 3a | Background, context and rationale | Sec. 1 and Sec. 2 |
| 3b | Target population and intended use | Sec. 1 and Sec. 5: population-level ranking of correlates, not an individual diagnostic tool |
| 3c | Known health inequalities | Sec. 1 (rise of FMD in young adults), Sec. 3.1 (who was excluded), Sec. 4.4 (subgroups and regions) |
| 4 | Objectives (development or validation) | Sec. 1, last paragraph |
| 5a | Data sources and representativeness | Sec. 3.1, Table 3, Supp. S3 (nonresponse) |
| 5b | Dates of data collection | Sec. 3.1: BRFSS 2025 (2022 and 2024 for transfer) |
| 6a | Setting and centres | Sec. 3.1: telephone survey in all states and territories |
| 6b | Eligibility | Sec. 3.1: aged 18 to 34 with a valid answer to the mental-health item |
| 6c | Treatments | Not applicable (survey data, no intervention) |
| 7 | Data preparation | Sec. 3.1 and 3.2, NB A (recoding), `src/pipelines.py` |
| 8a | Outcome definition | Sec. 3.1: `_MENT14D`, 14 or more mentally unhealthy days in the past 30 |
| 8b, 8c | Outcome assessors, blinding | Not applicable (self-report) |
| 9a | Choice of predictors | Sec. 3.1: 58 core-questionnaire items in 7 domains, items that encode the outcome excluded |
| 9b | Predictor definitions | Sec. 3.1, `data/feature_dictionary.csv` (written by NB A) |
| 9c | Predictor assessors | Not applicable (self-report) |
| 10 | Sample size | Sec. 3.2: 47,707 training and 11,927 test respondents, with 9,591 and 2,398 events. No formal sample-size calculation, as the size is set by the survey |
| 11 | Missing data | Sec. 3.2 and 4.4, Supp. S3 (item missingness, complete cases, MICE, response weights) |
| 12a | Data use and splitting | Sec. 3.2: stratified 80/20 split, 5-fold CV, 20 repeated splits |
| 12b | Predictor handling | Sec. 3.2 and 3.3: imputation with indicators and scaling for LR and RF, native missing values for boosting, cubic splines in the spline LR |
| 12c | Model type, tuning, internal validation | Sec. 3.2, selected hyperparameters in `data/best_params.json` (written by NB B) |
| 12d | Heterogeneity across clusters | Sec. 3.3 and 4.4: held-out Census regions and 10 folds of whole states, Supp. S4 |
| 12e | Performance measures and comparisons | Sec. 3.2: ROC-AUC, PR-AUC, Brier, calibration slope and intercept, paired bootstrap with Holm, decision curves |
| 12f | Model updating and recalibration | Sec. 3.2: Platt scaling on out-of-fold training predictions |
| 12g | How predictions were computed | NB B and C, saved models in `models/` after running NB B |
| 13 | Class imbalance | Sec. 3.2: class weights, followed by Platt recalibration |
| 14 | Fairness | Sec. 3.3 and 4.4: discrimination and calibration by sex, age, race and ethnicity, income, residence and region, Supp. S4 |
| 15 | Model output | Sec. 3.2: calibrated probability, Youden threshold fixed on training data |
| 16 | Training versus evaluation data | Sec. 3.3 and Supp. S6 (2022, 2024 and 2025 samples) |
| 17 | Ethics | Sec. 3.1: public de-identified data, no approval needed |
| 18a | Funding | Acknowledgments |
| 18b | Conflicts of interest | Disclosure of Interests |
| 18c | Protocol | No protocol was prepared |
| 18d | Registration | The study was not registered |
| 18e | Data sharing | Data and Code Availability: public CDC files, downloaded by `download_data.py` |
| 18f | Code sharing | Data and Code Availability: this repository |
| 19 | Patient and public involvement | None |
| 20a | Participant flow | Sec. 3.1 and Fig. 1 |
| 20b | Participant characteristics and missing data | Table 3, Sec. 3.1, Supp. S3 |
| 20c | Development versus evaluation distributions | Supp. S6 |
| 21 | Participants and events in each analysis | Sec. 3.2, Tables 4 and 6, Supp. S1 to S6 |
| 22 | Full model specification | NB B (code and saved model objects), `data/best_params.json` |
| 23a | Performance with CIs, including subgroups | Fig. 2, Tables 4 and 6, Sec. 4.4, Supp. S4 |
| 23b | Heterogeneity across clusters | Sec. 4.4, Supp. S4 |
| 24 | Model updating results | Fig. 2c (calibration before and after Platt scaling) |
| 25 | Interpretation | Sec. 5 |
| 26 | Limitations | Sec. 5, second paragraph |
| 27a | Poor-quality or missing input data in use | Sec. 5: the model is not proposed for individual use, missing inputs handled as in Sec. 3.2 |
| 27b | User interaction and expertise | Not applicable (no deployed tool) |
| 27c | Next steps | Sec. 5 and 6: longitudinal data, another national survey |
