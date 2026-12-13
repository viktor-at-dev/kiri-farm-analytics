#  DECSIONS FOR MODEL SELECTION
1. **Classifying hand written digits** (20 trees were used)
We accept the **20-tree Random Forest** as our **confidence-gated staging baseline** (`yellow-light` status) for handwritten digit classification, while explicitly prohibiting autonomous database auto-filing. All multi-digit farm IDs must pass an atomic, layered confidence gate—requiring  90% vote agreement (`18/20` trees) for standard digits, unanimous `1.00` agreement (`20/20` trees) or mandatory review for weak digits `5`, `6`, and `8`, and zero competing partner votes on high-confusion pairs (`1` vs. `7`)—with any single failing digit routing the entire farm ID to human verification.
![hand written digits decision report](adr-001-digitization.md)

2. **Optimize SVC parameters via a custom log loss function**
We select `{'C': 0.1, 'gamma': 0.01}` with `SVC(probability=True)` tuned under our custom confidence-penalizing log-loss (`custom_scoring_function`) as the validated SVC configuration from the brew-quality assay benchmark shows (`0.0940 +/- 0.0067` CV custom loss; `0.0794` train custom loss), using this metric-driven selection workflow as the baseline pattern to adapt and re-verify on ministry soil-chemistry data.
![svc tunning decsion report](adr-002-chemistry.md)

3. **Select Random Forest Baseline Over Complex Neural Network for 8-Crop Survey Classification**(final decsion, the actual farm data)
We adopt the **Random Forest** (`0.4483` test accuracy) as our **initial research and evaluation baseline** for the 8-crop survey task, rejecting the Keras neural network and keeping the other four classical families as secondary comparison points while prioritizing **feature engineering and preparation** next before changing model architectures.
![classifier comparison report](adr-003-crop-model.md)
