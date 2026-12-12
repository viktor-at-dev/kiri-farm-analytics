# ADR-002: Optimize SVC Hyperparameters via Confidence-Penalizing Custom Log-Loss (`{'C': 0.1, 'gamma': 0.01}`) Ahead of Soil-Chemistry Rollout model use

**Status:** Accepted

## Context
Before the ministry releases soil-chemistry data for crop recommendations, we must validate our classification and selection workflow on a structurally similar tabular problem: predicting brew quality from laboratory assay measurements. High raw accuracy (such as ~97% in baseline evaluation) treats every wrong prediction as identical regardless of how confident the model was. In a crop-recommendation setting, a confident wrong prediction (for example, recommending a crop with high certainty when wrong) can lead to wasted seed, fertilizer, and labor for farmers, while minority classes can be masked if accuracy is the sole selection metric. Stratified grid search on our brew-quality assay dataset using our custom log-loss scorer selected `{'C': 0.1, 'gamma': 0.01}`, achieving a mean CV custom loss of `0.0940 +/- 0.0067` (training custom loss `0.0794`)
## Criteria
Chosen before evaluating candidate configurations on the target selection metric, a winning SVC configuration must:
1. Minimize our custom log-loss (`greater_is_better=False` via `predict_proba`) so confident wrong predictions incur higher penalties than uncertain ones.
2. Generalize across stratified cross-validation folds without severe train-to-validation overfitting or wide fold-to-fold variance.
3. Produce usable class probability estimates (`SVC(probability=True)`) to support risk-aware downstream decisions rather than relying solely on hard class labels.

## Options
1. **Option A — Grid Search with `SVC(probability=True)` Scored by Custom Log-Loss (Selected):**
   Tune `C` in `[0.1, 1, 10]` and `gamma` in `[0.01, 0.1, 1]` using `GridSearchCV` with stratified folds and `make_scorer(custom_scoring_function, greater_is_better=False, response_method='predict_proba')`, selecting `{'C': 0.1, 'gamma': 0.01}`.
   ![model parameters](figures/params.png)
   * *Pros:* Penalizes overconfident errors via probability outputs; achieved `0.0940 +/- 0.0067` CV custom loss with a small train-to-CV gap (`0.0794` vs. `0.0940`) and smoother margin regularization (`C=0.1`).
   * *Cons:* `SVC(probability=True)` adds internal Platt-scaling overhead and slower runtime; requires verifying probability calibration and feature scaling (`Pipeline`) on soil-chemistry data.
2. **Option B — Grid Search Scored by Raw Accuracy (Rejected):**
   Select `(C, gamma)` based on classification accuracy (~97% range).
   * *Pros:* Simple and intuitive to report.
   * *Cons:* Ignores prediction confidence, masks minority-class behavior, and allows overconfident errors to slip through unpenalized.
3. **Option C — Adopting Higher Regularization Relaxation (`C=10`) Without Verified Stratified CV Evidence (Rejected):**
   Carry over `{'C': 10, 'gamma': 0.01}` from external/reference expectations rather than the configuration selected on our actual stratified run.
   * *Pros:* Matches external reference notes if identical preprocessing/splits are used.
   * *Cons:* Contradicts our actual stratified CV result (`{'C': 0.1, 'gamma': 0.01}`) and risks sharper decision boundaries / less conservative probability margins.

## Decision
We select `{'C': 0.1, 'gamma': 0.01}` with `SVC(probability=True)` tuned under our custom confidence-penalizing log-loss (`custom_scoring_function`) as the validated SVC configuration from the brew-quality assay benchmark (`0.0940 +/- 0.0067` CV custom loss; `0.0794` train custom loss), using this metric-driven selection workflow as the baseline pattern to adapt and re-verify on ministry soil-chemistry data.
![cross validation](figures/cv.png)

## Consequences
* **What This Commits Us To:**
  * Recording `{'C': 0.1, 'gamma': 0.01}` and `0.0940 +/- 0.0067` as our verified brew-quality result in  and ensuring preprocessing steps (such as feature scaling) sit cleanly inside the cross-validation pipeline when moving to soil-chemistry data.
  * Evaluating soil-chemistry models with the same confidence-aware custom log-loss (paired with calibration and domain checks) before treating any recommendation as high-confidence.
* **Where It Will Hurt:**
  * `SVC(probability=True)` increases training/tuning time compared to uncalibrated `SVC(probability=False)`, and internal probability estimation can be noisy when class counts are small.
  * Relying on a single lab-assay benchmark (brew quality) does not guarantee identical feature scales, noise profiles, or class distributions once soil-chemistry features arrive.
* **What Evidence Would Overturn This Decision:**
  * On soil-chemistry validation or held-out testing, `{'C': 0.1, 'gamma': 0.01}` underperforms alternative configurations or baselines on custom log-loss by a clear margin beyond fold variance (such as exceeding `[threshold]`), or exhibits severe miscalibration / high confident-error rates on crop classes.
  * Re-running with explicit `StratifiedKFold` and pipeline scaling shows `{'C': 0.1, 'gamma': 0.01}` is unstable across folds (high fold standard deviation relative to score differences) or overfits compared to a simpler/better-calibrated alternative.
