# Development Log

## v0.2 — Multi-City Temperature Linear Model (`improved_model.py`)
* **Hypothesis** → Adding temperature readings across multiple cities (`Madrid_temp`, `Seville_temp`, `Valencia_temp`, `Bilbao_temp`, `Barcelona_temp`) to predict `load_shortfall_3h` will capture broader weather variation and improve on a single variable, even though regional temperatures co-vary and will leave most variance unexplained.This hypothesis was formalized from low variance explanation by a singe predictor variable model on a v0.1
* **Change** → Switched to multi-city `load_shortfall_3h` regression, cleaned numeric string columns (`Valencia_wind_deg`, `Seville_pressure`), dropped rows containing nulls (such as `Valencia_pressure`), and ran OLS alongside VIF, Durbin-Watson, and residual diagnostics.
* **Result** → Full-dataset fit reached $R^2 \approx 0.0682$ and $\text{RMSE} \approx 5,091.73$; the test split reached $R^2 \approx 0.0718$ (~7.2% explained variance vs. ~92.8% unexplained) and $\text{RMSE} \approx 5,098.73$.
* **Diagnosis** → While adding predictors never lowers raw in-sample $R^2$, test $R^2$ (`~0.0718`) stayed modest and VIFs ranged from `7,006.73` (`Madrid_temp`) to `14,491.98` (`Valencia_temp`). High VIFs mean much of a predictor's variation is predictable from the other features—adding redundant complexity rather than independent signal—while Durbin-Watson (`~1.9733`) showed negligible autocorrelation and residuals (`mean ≈ -145.18`, `std ≈ 5,096.66`) showed no clear funneling.

![v0.2 VIF  Diagnostics](figures/v02_vif.png)

* **Decision** → Move away from adding raw collinear columns or dropping null rows blindly; prune/regularize features, scale inputs, and replace row-dropping on missing values with median imputation.

---

## v0.3 — Pruned & Regularized Pipeline (`final_pipeline.py`)
* **Hypothesis** → Filtering to `22` correlated features, scaling inputs with `StandardScaler`, applying median imputation, and using `Ridge` and `Lasso` (`alpha=1.0`) will stabilize weight magnitudes, select sparse features where appropriate, and lower error compared to v0.2—while still leaving most variance unexplained under a linear model.
* **Change** → Filtered features by correlation (`22` features), imputed missing values with training-set medians, standardized features (`fit_transform` on train, `transform` on test/inference), trained `Ridge` and `Lasso` at `alpha=1.0`, verified `pickle` serialization (`np.allclose`), and generated `submission.csv`.
* **Result** → On the test split, `Ridge` (`alpha=1.0`) achieved $R^2 \approx 0.1510$ and $\text{RMSE} \approx 4,581.04$ (~10.2% lower than v0.2's `~5,098.73` test RMSE), and `Lasso` (`alpha=1.0`) achieved $R^2 \approx 0.1511$ and $\text{RMSE} \approx 4,580.81$.

![Initial model](figures/model1_metrics.png)
![ridge model](figures/ridge_model_metrics.png)

* **Diagnosis** → All features remained active under `Lasso` at `alpha=1.0`—indicating the penalty was too mild to zero out coefficients, whereas pushing `alpha` too high risks over-shrinking weights and underfitting. Furthermore, ~84.9% of variance remains unexplained, and running correlation filtering before the train-test split—alongside keeping correlated temperature columns—is a methodological flaw that must be flagged.
* **Decision** → Shoulld not ship (`ridge_model.pkl` and `submission.csv`),if shipped should act as as a baseline decision-support artifact with explicit human-supervision guardrails not a model to be trusted for automation  .Rather than chasing endless linear `alpha` tuning switch to non-linear mdels a majority of the variance can not be explained by the model suggesting relationships too complex to map linearly.We should  target non-linear models plus leakage-free preprocessing next.
---

> **Domain & Target Pivot Note:** `v0.1` established the single-variable regression workflow on an initial `Standard_yield` dataset (`RMSE ≈ 0.1154`). Beginning in `v0.2`, modeling pivoted to the primary `load_shortfall_3h` grid dataset (`RMSE ≈ 5,098.73` → `~4,581.04`); error scales should therefore be compared across `v0.2–v0.3` rather than directly against `v0.1`.

## v0.1 — Single-Variable Linear Baseline (`base_model.py`)
* **Hypothesis** → A single environmental variable (`Rainfall`) carries enough linear relationship with the target (`Standard_yield`) to set a simple baseline, though a single predictor is unlikely to explain much total variance on its own.
* **Change** → Fit a baseline simple linear regression (`slope ≈ 8.773e-06`, `intercept ≈ 0.5239`) and evaluated generalization on an 80/20 train-test split (`random_state=42`).
* **Result** → Full-dataset fit gave $R^2 \approx 0.00154$, $\text{MAE} \approx 0.0877$, $\text{MSE} \approx 0.01248$, and $\text{RMSE} \approx 0.1117$; the test split gave $R^2 \approx 4.806 \times 10^{-5}$, $\text{MAE} \approx 0.0900$, $\text{MSE} \approx 0.01332$, and $\text{RMSE} \approx 0.1154$.
* **Diagnosis** → Train and test metrics stay close together—pointing to consistent underfitting rather than overfitting—while residuals (`mean ≈ 0.00719`, `std ≈ 0.1152`) look roughly symmetric around zero without severe bias. residuals form a symmetric bell shape sugggesting normality but further analysis using qq plots should be done.

![v0.1 model_distributions](figures/modelv0.1_residual_distributions.png)

* **Decision** → Add multi-predictor features in the next iteration rather than over-interpreting a single weak linear predictor to try and find out if more of the response variable variance can be explained by the model.

