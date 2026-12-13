# ADR-003: Select Random Forest Baseline Over Complex Neural Network for 8-Crop Survey Classification

**Status:** Proposed

## Context
We evaluated crop classification on real survey data where 14 messy raw crop labels (containing typos and stray whitespace) were standardized into 8 target crops (`banana`, `cassava`, `coffee`, `maize`, `potato`, `rice`, `tea`, `wheat`), tested on `n = 1,131` samples. Across six candidate approaches—five classical model families evaluated under stratified 5-fold cross-validation plus a Keras neural network—the Random Forest achieved the strongest test performance (`0.4483` accuracy; `0.39` macro F1; `0.44` weighted F1). Per-class test performance remains uneven: `tea` (`0.70` precision, `0.75` recall, `0.73` F1; `support = 198`) and `potato` (`0.48` precision, `0.59` recall, `0.53` F1; `support = 173`) lead, whereas `maize` (`0.18` precision, `0.12` recall, `0.14` F1; `support = 69`) and `rice` (`0.32` precision, `0.24` recall, `0.28` F1; `support = 49`) lag sharply.


## Criteria
Before selecting a model, candidate approaches are judged on:
1. **Stratified Cross-Validation Mean & Fold Stability:** Must evaluate across stratified folds (preventing majority-class fold skew) and maintain consistency across splits rather than relying on a single split or an average that masks wide fold-to-fold swings in the wild.
2. **Compute & Tuning Practicality vs. Gain:** Higher complexity (such as a neural network) is justified only if it delivers clear, converged gains over simpler models without excessive tuning and compute overhead.
3. **Safe Per-Crop Behavior Under Error:** Must avoid silent overconfidence where error rates are high, and support human-in-the-loop oversight rather than unverified automation.

## Options
1. **Option 1 — Random Forest Baseline Under Stratified Validation (Selected):**
   Use Random Forest as our initial benchmark across the 8 cleaned crop classes (`0.4483` test accuracy).
   * *Pros:* Highest test accuracy (`0.4483`) among evaluated candidates; avoids neural network training/tuning overhead; provides a clear baseline for iterative improvement.
   * *Cons:* Roughly 5 in 9 predictions are wrong overall; weak recall on `maize` (`0.12`) and `rice` (`0.24`); unsuitable for unsupervised deployment.
   ![random forest report](figures/random_forest_report.png)
2. **Option 2 — Keras Neural Network (Rejected):**
   Train a neural network on the survey features.
   * *Pros:* Flexible nonlinear capacity in principle.
   * *Cons:* Wide gap between training and validation curves indicated overfitting, curves did not converge, accuracy was not decisively ahead of simpler models, and compute/tuning cost was high.
   ![neural network inadequecy](figures/neural-network_train.png)
  
3. **Options 3–6 — Remaining Four Classical Model Families Evaluated Under Stratified 5-Fold CV (Rejected for Now):**
   The other four classical families tested under stratified 5-fold cross-validation.
    ![overall ranking](figures/error_bars.png)
   * *Pros:* Diverse tabular modeling assumptions and lower overhead than deep networks.
   * *Cons:* Trail the Random Forest baseline on the current survey evaluation; kept as reference benchmarks rather than the primary baseline.

## Decision
We adopt the **Random Forest** (`0.4483` test accuracy) as our **initial research and evaluation baseline** for the 8-crop survey task, rejecting the Keras neural network and keeping the other four classical families as secondary comparison points while prioritizing **feature engineering and preparation** next before changing model architectures.

## Consequences
* **What the Ministry Must NOT Use This Model For:**
  * Must **not** rely on `0.4483` overall accuracy alone as proof of readiness (`~55%` overall error rate).
  * Must **not** use the model for automated crop recommendations, subsidy/input allocation, or unsupervised decisions—especially for **maize** (`0.12` recall, `0.14` F1) and **rice** (`0.24` recall, `0.28` F1)—without human agronomist oversight.
* **Next Lever & Operational Guardrails:**
  * Pursue **feature engineering and preparation** first (and audit upstream label/class-imbalance effects) before attempting another architecture swap.
  * Require human supervision on all model outputs until accuracy, fold stability, and minority/high-risk crop metrics (`maize`, `rice`) clear explicit deployment thresholds.
* **What Would Overturn This Decision:**
  * Feature improvements or re-evaluation under stratified splits show another model family consistently beating Random Forest on both mean score and fold-to-fold stability without overfitting.
  * Target/label audits reveal label mapping errors among the 14 raw crop labels that invalidate the current 8-class split and require re-baselining.
