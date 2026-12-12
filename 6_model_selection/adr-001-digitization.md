# ADR-001: Stage a Confidence-Gated 20-Tree Random Forest Baseline for Handwritten Farm-Survey Digit Recognition (No Autonomous Auto-Filing)

**Status:** Accepted (Staging Only — Yellow Light)

## Context
The agricultural digitization pipeline must transcribe handwritten farm identification numbers from decades of physical paper surveys before large-scale archive scanning begins. Because each survey is indexed by farm ID, a single misread digit (such as confusing `1` with `7` or misclassifying curved digits) permanently files a historical record under the wrong farm. A 20-tree Random Forest trained on the transformed synthetic calibration bank achieved `89.1%` overall accuracy, with digits `5`, `6`, and `8` ranking measurably lowest (`0.80–0.84` F1). We must decide whether and under what operational boundaries this model can serve as our staging baseline before real physical archives are scanned.

## Criteria
To qualify as a staging baseline for handwritten farm-ID transcription prior to inspecting model scores, a candidate must satisfy four conditions:
2. **Probability-Gated Error Control:** Expose per-class confidence estimates capable of isolating ambiguous predictions so the false auto-file rate on accepted IDs remains below `[0.5%–1.0%]`.
3. **Human-Review Feasibility:** Keep manual verification queues at or below `[35%–40%]` of multi-digit farm IDs under gating rules so clerk review time remains materially lower than full manual transcription.
4. **Deterministic CPU Reproducibility:** Train and score reproducibly on standard CPU hardware (`16 GB` RAM class) with fast iteration times for hyperparameter tuning and CI checks.

## Options
1. **Option A — 20-Tree Random Forest with Strict Confidence Gates (Selected):**
   Use the 20-tree Random Forest (`89.1%` calibration accuracy) strictly as a confidence-gated staging baseline after tuning hyperparameters to try and improve the models predictions on the numbers 5,6 and 8. Done once via attempts such as gridsearch and cross validation to avoid babysitting a model in production (`n_estimators`, `max_depth`, `min_samples_leaf`), routing any low-confidence digit or weak-class read to human verification.
   * *Pros:* Meets baseline separability (`89.1%`), provides discrete tree-vote probabilities (`1/20` increments) for gating, requires minimal compute, and prevents unverified auto-filing. ![model accuracy](figures/accuracy.png)
   * *Cons:* Uncalibrated raw vote fractions; digits `5`, `6`, and `8` (`0.80–0.84` F1) will trigger heavy human review until tuned; synthetic calibration accuracy does not guarantee resilience to real paper wear-and-tear.
2. **Option B — Autonomous Auto-Filing with the Unmodified 20-Tree Random Forest (Rejected):**
   Deploy the `89.1%` model directly to auto-populate database farm IDs without confidence thresholds.
   * *Pros:* Fastest initial throughput and zero gating logic.
   * *Cons:* Unacceptable data corruption risk. At `89.1%` per-digit accuracy, a `[5]`-digit farm ID has roughly a `44%`  of containing at least one misread digit, silently corrupting historical records.
   ![digit f1 score](figures/f1_score.png)
3. **Option C — Immediate Escalation to Deep CNN / Heavy Gradient-Boosted Ensemble (Rejected for Baseline):**
   Skip tree baselines and build a deep neural network or large multi-model ensemble before establishing gating and real-scan benchmarks.
   * *Pros:* Potentially higher ceiling on degraded handwriting and curved digits (`5`, `6`, `8`).
   * *Cons:* Premature complexity before measuring real physical scan noise, heavier compute/tuning overhead, and less transparent failure diagnostics during early pipeline validation.
4. **Option D — Full Manual Transcription Without ML Pre-Filtering (Rejected):**
   Transcribe all historical paper surveys manually without a digit classifier.
   * *Pros:* Avoids algorithmic auto-file bugs (subject only to human keying error).
   * *Cons:* Fails archive digitization throughput requirements across decades of paper surveys.

## Decision
We accept the **20-tree Random Forest** as our **confidence-gated staging baseline** (`yellow-light` status) for handwritten digit classification, while explicitly prohibiting autonomous database auto-filing. All multi-digit farm IDs must pass an atomic, layered confidence gate—requiring $\ge 0.90$ vote agreement (`18/20` trees) for standard digits, unanimous `1.00` agreement (`20/20` trees) or mandatory review for weak digits `5`, `6`, and `8`, and zero competing partner votes on high-confusion pairs (`1` vs. `7`)—with any single failing digit routing the entire farm ID to human verification while hyperparameter tuning and real-scan shadow validation proceed.

## Consequences
* **What This Commits Us To:**
  * Implementing atomic whole-ID gating logic and logging per-digit confidence distributions in `[path/to/notebook_or_script]` before touching live records.
  * Running targeted hyperparameter tuning (`n_estimators`, `max_depth`, `min_samples_leaf`) focused on raising `5`, `6`, and `8` above `0.90` F1, followed by a blind shadow-mode pilot against double-keyed human ground truth on real scanned forms.
* **Where It Will Hurt:**
  * **High Initial Review Queue:** Ministry clerks and QA reviewers will face elevated manual verification rates—especially on farm IDs containing `5`, `6`, or `8`—until tree count and depth tuning tighten vote margins.
  * **Synthetic-to-Real Calibration Gap:** Tree vote fractions on transformed synthetic digits may be overconfident on real archival artifacts (faded ink, paper creases, bleed-through, skew) not captured by synthetic transforms.
* **What Evidence Would Overturn This Decision (Bench Triggers):**
  * **False Auto-File Breach:** A blind shadow audit on real scanned surveys shows `0.5-1`% of confidence-gated farm IDs filed under the wrong farm number.
  * **Weak-Digit Stagnation:** Digits `5`, `6`, or `8` drop below `0.80` F1 on real scan patches or fail to exceed `0.90` F1 after hyperparameter tuning.
  * **Queue Bottleneck:** More than `[40%]` of scanned forms fail confidence gates during shadow piloting, eliminating net time savings over manual validation.
  * **Calibration Breakdown:** Physical paper degradation causes uncalibrated overconfidence on real scans, forcing a pivot to a calibrated model family (e.g., Platt/isotonic-calibrated gradient boosting or a CNN trained on labeled real scan crops).
