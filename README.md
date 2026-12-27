# Sleep and Frequent Mental Distress among U.S. Young Adults (BRFSS 2025)

Code for the paper submitted to **TAIMMA 2027**:

> **Explainable Machine Learning of Behavioural, Health and Socioeconomic Correlates of Frequent Mental Distress among U.S. Young Adults in BRFSS 2025**
> Nguyen Thanh Nguyen, Pham Quang Cuong, Nguyen Phuoc Thinh, Thu Le. PKTmode LAB, FPT University HCM City, Vietnam.

The study uses 59,634 adults aged 18 to 34 from the CDC Behavioral Risk Factor Surveillance System 2025. It compares logistic regression, random forest, XGBoost and LightGBM on 58 predictors, explains the most suitable model (LightGBM) with SHAP, reports every ranking with and without the three predictors measured alongside the outcome (depression diagnosis, difficulty concentrating, physically unhealthy days), and checks whether the ranking of sleep holds across sensitivity scenarios, other importance methods, missing-data scenarios, subgroups, held-out regions and states, repeated splits, survey-design resampling and models trained on BRFSS 2024 and 2022.

The repository holds only code, the paper source and the TRIPOD+AI checklist. Data, models, tables, figures and the supplementary material are all rebuilt by running the steps below.

## Repository layout

| Path | Contents |
|---|---|
| `A_du_lieu_va_EDA.ipynb` | Part A: read BRFSS 2025, select ages 18 to 34, build the FMD label, encode 58 predictors, descriptive tables and figures |
| `B_mo_hinh_va_danh_gia.ipynb` | Part B: 80/20 split, preprocessing pipelines, tuning of four models, test-set evaluation, Platt calibration fixed on training data, Holm correction |
| `C_giai_thich_va_do_vung.ipynb` | Part C: SHAP, sleep profile relative to 8 h, adjusted odds ratios, sensitivity scenarios S1 to S7, permutation importance, repeated splits, 2024 to 2025 check, Step 12: the nine extra experiments of the second review and the paper figures (saved to `paper/figures/`), and Step 13: the reviewer checks (predictor sets without proximal predictors, spline LR and decision curves, missing data, subgroups, held-out regions and states, uncertainty of the SHAP shares, 2022 to 2025 sample differences), Fig. 3 and the supplementary tables S1 to S6 with Fig. S1 (saved to `supplementary/`) |
| `src/pipelines.py` | Shared preprocessing and cross-validation helpers |
| `download_data.py` | Downloads the CDC data files |
| `requirements.txt` | Python packages |
| `paper/` | LaTeX source (Springer LNCS) and bibliography |
| `TRIPOD_AI_checklist.md` | Where each TRIPOD+AI item is reported |
| `data/`, `models/`, `figures/`, `supplementary/` | Empty in the repository, filled when the code runs |

## Reproduce everything

1. Install Python 3.10 or newer, then `pip install -r requirements.txt`.
2. Download the data (about 1 GB in total): `python download_data.py`. This fills `BRFSS_2025/`, `BRFSS_2024/` and `BRFSS_2022/`.
3. Run the notebooks in order: `A_du_lieu_va_EDA.ipynb`, then `B_mo_hinh_va_danh_gia.ipynb`, then `C_giai_thich_va_do_vung.ipynb`. Part B tunes four models and takes the longest.

```
download_data  ->  A  ->  data/clean_features.parquet  ->  B  ->  models/*.joblib  ->  C
```

## Data

The data are public and come from the CDC:

- BRFSS 2025: https://www.cdc.gov/brfss/annual_data/annual_2025.html (`LLCP2025XPT.zip`)
- BRFSS 2024, for the temporal check only: https://www.cdc.gov/brfss/annual_data/annual_2024.html (`LLCP2024XPT.zip`)
- BRFSS 2022, for the temporal check with sleep: https://www.cdc.gov/brfss/annual_data/annual_2022.html (`LLCP2022XPT.zip`)

If the download script is refused by the CDC server, download the zip files in a browser and place them in `BRFSS_2025/`, `BRFSS_2024/` and `BRFSS_2022/`.

## Main results

| Result | Value |
|---|---|
| Test ROC-AUC of LightGBM | 0.823 (95% CI 0.812 to 0.832) |
| Gain over logistic regression | 0.003 (Holm-adjusted p = 0.048), 0.002 over a spline logistic regression |
| Without the three proximal predictors | ROC-AUC 0.780, gain over LR 0.010, sleep 2nd of 55 predictors |
| Sleep hours, SHAP rank | 4th of 58 predictors, 1st among behaviours |
| Lowest predicted probability and adjusted odds | 8 h of sleep |
| Trained on 2024, tested on 2025 | ROC-AUC 0.818 (53 predictors shared by both years) |
| Trained on 2022, tested on 2025 | ROC-AUC 0.822, sleep 4th overall and 1st among behaviours |

The associations are cross-sectional and do not show that sleep causes distress.

## Data source

Centers for Disease Control and Prevention. Behavioral Risk Factor Surveillance System Survey Data 2025. Atlanta, Georgia: U.S. Department of Health and Human Services.
