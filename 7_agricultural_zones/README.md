# Maji Ndogo Agricultural Zoning & Anomaly Atlas

## 1. Front Matter

This atlas maps **5,654 agricultural fields** across Maji Ndogo using eight environmental and field measurements—without using crop labels or administrative boundaries during clustering. It is prepared for ministry planning officials, extension directors, and field-inspection teams as a hypothesis-first reference for drafting planning zones that follow physical and survey profiles rather than existing province lines. **First Edition — December 20, 2026.** This edition cannot be used to look up verified crop suitability, causal yield guarantees, farm-level ownership records, or approved subsidy allocations.


---

## 2. How the Zones Were Drawn

An **elbow curve** tracks how tightly fields pack around their cluster centers which we call the(within-cluster sum of squares, or inertia) as you split the survey into more groups (`k`). Adding clusters always lowers inertia mechanically, so the useful question is where extra splits or grouping stop buying major structural separation and start slicing noise. Across `k = 1` to `10`, inertia fell from `45,232.00` to `27,338.84` at `k = 4` (`-39.6%` cumulative; `-12.4%` from `k = 3` to `4`), and the `ratio_of_ratios` stepped down from `1.0704` to `1.0200` right before `k = 4 → 5` slipped into single-digit percentage drops (`-9.9%`).

I cut at **`k = 4`** as a provisional zoning baseline because it captures the last double-digit inertia drop, aligns with a horizontal cut just above Ward distance `25` (`~25.3`) across four major dendrogram stems, and avoids funding a fifth administrative unit—staffing, fertilizer logistics, and monitoring—before field trials prove it is not noise[cite: 3, 4]. **A different defensible cut exists:** a stricter fiscal or macro-regime reading could defend `k = 2` or `k = 3` (where top-level merges are largest), while a higher-resolution agronomic audit could defend `k = 5` or `k = 6`if field trials show the internal sub-branches on the orange and purple sides behave as distinct systems[cite: 3, 4].It is thus entirely domain specific and cluster number can be urther driven by official constraints, needs and actual findings. 

![Plate 1 — Elbow curve of inertia from k = 1 to 10 ](plates/plate1_elbow.png)
![Plate 1.1 Inertia ratios and ratio to ratio changes in inertia](plates/ratios%20and%20inertia.png)

![Plate 2 — Ward linkage dendrogram on a 500-field sample with red cut line near distance 25.3](plates/plate2_ward_dendrogram_cut.png)

---

## 3. The Zone Plates

*Note on units and provenance: crop suitability and causal mechanisms are excluded from cluster personas and held for field verification to prevent misleading readers, domain knowledge can however be applied when determining the right crops based on the cluster specs together with *

### Low-Rainfall Zone (Cluster 0)

A dry, moderately elevated profile with the lowest rainfall and soil fertility in the four-zone partition, paired with a mid-tier yield relative to the other clusters. Its baseline pollution remains moderate-low compared with Cluster 1, and its average plot size sits near the middle of the survey.

| Metric | Centroid Value | Relative Position (k = 4) |
| --- | ---: | --- |
| Elevation | 699.78 | Mid-high |
| Rainfall | 750.68 | Lowest |
| Ave_temps | 13.04 | Lowest |
| Soil_fertility | 0.59 | Lowest |
| pH | 5.58 | Moderate-low |
| Pollution_level | 0.21 | Second-highest |
| Plot_size | 3.92 | Near-middle |
| Standard_yield | 0.55 | Second-highest |

* **Plates:** Plate 2 (orange macro-branch context)[cite: 3]; Plate 3 (Cluster 0 centroid row).

### High-Pollution, Low-Yield Zone (Cluster 1)

Characterized by the highest pollution reading and the lowest standardized yield among the four clusters, despite receiving substantially more rainfall than Cluster 0. Its elevation, temperature, soil fertility, pH, and plot size sit close to the broader survey middle, making the pollution–yield pairing its defining numerical contrast.

| Metric | Centroid Value | Relative Position (k = 4) |
| --- | ---: | --- |
| Elevation | 668.50 | Second-lowest |
| Rainfall | 1130.76 | Second-lowest |
| Ave_temps | 13.29 | Second-highest |
| Soil_fertility | 0.61 | Second-lowest |
| pH | 5.46 | Second-lowest |
| Pollution_level | 0.67 | Highest |
| Plot_size | 3.94 | Second-largest |
| Standard_yield | 0.42 | Lowest |

* **Plates:** Plate 2 (hierarchical branch context)[cite: 3]; Plate 3 (Cluster 1 centroid row).

### High-Rainfall, Low-pH, High-Yield Zone (Cluster 2)

Represents the highest elevation, highest rainfall, highest average temperature, highest soil fertility, lowest pH (most acidic), smallest average plot size, and highest standardized yield in the table. Pollution remains low relative to Clusters 0 and 1.

| Metric | Centroid Value | Relative Position (k = 4) |
| --- | ---: | --- |
| Elevation | 742.81 | Highest |
| Rainfall | 1680.02 | Highest |
| Ave_temps | 13.69 | Highest |
| Soil_fertility | 0.66 | Highest |
| pH | 4.91 | Lowest (most acidic) |
| Pollution_level | 0.16 | Second-lowest |
| Plot_size | 3.64 | Smallest |
| Standard_yield | 0.64 | Highest |

* **Plates:** Plate 2 (hierarchical branch context)[cite: 3]; Plate 3 (Cluster 2 centroid row).

### Low-Elevation, Low-Pollution, Near-Neutral Zone (Cluster 3)

Defined by the lowest elevation, lowest pollution level, highest (most near-neutral) pH, and largest average plot size, combined with high rainfall and high soil fertility. Its standardized yield sits below both Cluster 2 and Cluster 0 despite those favorable baseline readings.

| Metric | Centroid Value | Relative Position (k = 4) |
| --- | ---: | --- |
| Elevation | 385.21 | Lowest |
| Rainfall | 1627.78 | Second-highest |
| Ave_temps | 13.13 | Second-lowest |
| Soil_fertility | 0.65 | Second-highest |
| pH | 6.28 | Highest (near-neutral) |
| Pollution_level | 0.06 | Lowest |
| Plot_size | 4.14 | Largest |
| Standard_yield | 0.49 | Second-lowest |

* **Plates:** Plate 2 (hierarchical branch context)[cite: 3]; Plate 3 (Cluster 3 centroid row).

---

## 4. The Anomaly Register

* **Flagged Count:** **283 fields** 
* **Pattern Reading:** Hybrid rather than purely uniform or purely scattered—one tight anomaly island sits near the top-center (`dim 1 ≈ 10–20, dim 2 ≈ 60–68`), accompanied by denser pockets along the bottom and lower-right fringes (`dim 2 ≈ -60 to -30`) and scattered interior/edge singletons[cite: 5].
* **Inspection Guidance:** Inspect the tightly grouped anomaly island at the top-center of the map (`dim 1 ≈ 10–20, dim 2 ≈ 60–68`) first, as its dense packing makes it the strongest candidate to test for a shared cause—such as(purely suggestive and not to be linked with cause) a data-entry/unit error, a specific survey batch, or a distinct sub-regime—by pulling a small sample and comparing their original feature values[cite: 5]. Do not treat the gap between that island and the main cloud as a measure of real-world difference; t-SNE exaggerates spacing and does not preserve global distances[cite: 5]. Next, prioritize the denser pockets along the bottom and lower-right fringes (`dim 2 ≈ -60 to -30`) before chasing isolated interior or edge singleton outliers, since limited staffing budgets make inspecting every outlier impractical[cite: 5]. In all cases, treat visual closeness—or separation—on this map strictly as a triage clue: never assume closely spaced anomalies share a root cause, or that scattered ones cannot, until you verify the underlying raw records[cite: 5].

![Plate 4 — Anomalous fields (283 flagged) overlaid on the 2D t-SNE projection](plates/plate4_tsne_anomalies.png)

---

## 5. Methodology Annex

* **t-SNE Locality Limit:** t-SNE preserves local neighborhoods, not global distances or true inter-cluster spacing; empty gaps and relative coordinates between clusters on Plate 4 carry no metric meaning on their own[cite: 5].
* **Dendrogram Sample Scope:** Plate 2 was constructed on a **500-field sample** using Ward linkage rather than all 5,654 fields, so branch heights and sub-merges are indicative, rather to be treated as a sample representation until verified at full scale[cite: 3].
* **Model Partition vs. Geology:** K-Means clustering was stabilized with fixed seeds and multiple initializations, but the four zones remain a model partition of survey features—not geological boundaries or proven agronomic regimes.
* **Contamination Assumption:** The Isolation Forest's **5% contamination rate** (yielding the 283-field register) was a modeling assumption, not an empirical discovery of true field defects as such it carries risk of overlabelling or underlabelling outliers with it.
