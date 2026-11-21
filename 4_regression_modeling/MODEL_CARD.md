# Model Card: Linear Weather Benchmark (`ridge_model.pkl`)

A benchmark reference card for the `v0.2` regularized linear probe on `load_shortfall_3h`. **Status: Benchmark Floor Only — Not Approved for Operational Dispatch if used should strictly be under human supervision.**

---

## Model Overview
- **Role:** Reproducible linear baseline (`v0.2`) used to test whether surface weather features under a linear functional form adequately explain 3-hour grid load shortfall, and to provide a minimum performance floor for `v0.3+` non-linear models.
- **Algorithm & Preprocessing:** `Ridge(alpha=1.0)` trained on `22` meteorological features (`feature_cols`) with training-set median imputation and `StandardScaler`. Evaluated alongside `Lasso(alpha=1.0)`.
- **Key Finding:** Linear weather predictors are **insufficient** for operational shortfall forecasting ($R^2 = 0.1510$, $\text{RMSE} = 4,581.04$), leaving ~84.9% of target variance unexplained.

---

## Benchmark Results

| Iteration | Model | Features | Split | Test $R^2$ | Test RMSE | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `v0.1` | OLS (`improved_model.py`) | 5 city temps | Random 80/20 | `0.0718` | `5,098.73` | Severe collinearity (VIF > 7,000); underfit |
| `v0.2` | Lasso (`alpha=1.0`) | 22 weather | Random 80/20 | `0.1511` | `4,580.81` | No sparsity at `alpha=1.0`; underfit |
| **`v0.2`** | **Ridge (`alpha=1.0`, artifact)** | **22 weather** | **Random 80/20** | **`0.1510`** | **`4,581.04`** | **Frozen as linear benchmark floor** |

![OLS model](figures/model1_metrics.png)
At an alpha of 1.0 both the ridge and lasso model showed deviation in their metrics but the deviation between them was minor and barely non zero and hence lasso was used to critique the model on basis of penalty coefficient. Improvement was however noted from the least squares model
![Lasso model](figures/lasso_model.png)

---

## Intended & Prohibited Uses
- **Intended Use:** Offline benchmarking (`submission.csv` baseline and regression test for `v0.3+` pipelines) to verify that non-linear models and engineered temporal features materially outperform a linear weather floor.
- **Prohibited Use:** automated dispatch,live control-room decision support. An expected error scale of $\text{RMSE} \approx 4,581$ without calibrated prediction intervals or grid-state awareness is unsuitable for operational decisions.

---

## Known Methodological Limitations (Why `0.1510` Is an Optimistic Ceiling)
1. **Temporal Leakage from Random Split:** Evaluation used a random 80/20 split (`random_state=42`) rather than a chronological holdout. Because 3-hourly weather readings are strongly autocorrelated, adjacent train/test timestamps make `0.1510` an **optimistic upper bound**; strict forward-in-time performance will be lower.
2. **Pre-Split Feature Filtering:** Correlation filtering (`22` features) was executed prior to the train-test split, introducing mild target-selection leakage. (Imputation and `StandardScaler` were fit strictly on the training split.)
3. **Unbundled Preprocessing State:** `ridge_model.pkl` stores the fitted estimator separately from the imputer, scaler, and `feature_cols` schema; `v0.4` should consolidate all steps into a single `sklearn.pipeline.Pipeline`.