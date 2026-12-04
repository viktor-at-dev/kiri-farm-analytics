![portfolio-checks](https://github.com/viktor-at-dev/kiri-farm-analytics/actions/workflows/portfolio-checks.yml/badge.svg)

# Ministry Soil & Environmental Compliance Inspector — Standard Operating Procedure (SOP)

## 1. Purpose & Scope

This system is designed for the Ministry Soil & Environmental Compliance Inspector to surface fields with elevated probabilities of heavy pollution (`Pollution_level > 0.7`) during routine operations, allowing teams to prioritize site checks and lab sampling.

**Do Not Use This System For:**

* **Punitive Enforcement Without Lab Proof:** Never use a model probability score alone to issue fines, revoke permits, or enforce penalties. A high score (`>= 0.70`) authorizes priority dispatch and sampling—not legal proof of contamination.
* **Certifying a Field as "Clean":** Never treat a low probability score (`< 0.30`) as official clearance that a plot is uncontaminated. Models produce false negatives; low-risk scores only place a field in standard monitoring, not guaranteed safety.

---

## 2. How the System Decides

The system compares a field's current soil and environmental readings against patterns from past confirmed incidents of heavy pollution. Based on how closely a plot matches those historical patterns, it assigns a pollution likelihood score (from `0.00` to `1.00`, where `1.00` is the strongest match) routes the field into one of three action levels:

* **High Priority (`>= 0.70`):** Immediate field dispatch—deploy with an inspection team to collect samples, record visual observations, and interview the farmer.
* **Moderate Priority (`0.30–0.69`):** Desk and remote verification before committing a field crew.
* **Standard Monitoring (`< 0.30`):** Keep under routine observation—never treat this score as official clearance that the field is clean.

---

## 3. Trust Tiers

| Stage | Tier / Condition | Operational Action |
| :--- | :--- | :--- |
| **Step 1 — Check Field Pollution Risk (Probability Tiers)** | `>= 0.70` | Immediate field dispatch (inspection team, physical sampling, visual check, farmer interview). |
| **Step 1 — Check Field Pollution Risk (Probability Tiers)** | `0.30–0.69` | Desk/remote verification first. |
| **Step 1 — Check Field Pollution Risk (Probability Tiers)** | `< 0.30` | Standard monitoring (never treated as "certified clean"). |
| **Step 2 — Check Crop Recommendation Reliability (Crop Trust Tiers)** | High-Reliability Crops (`F1 > 0.85` — rice, tea, coffee, maize, banana) | Fast-track the crop recommendation only after the plot passes Step 1 without an unresolved pollution flag. |
| **Step 2 — Check Crop Recommendation Reliability (Crop Trust Tiers)** | Review-Required Crops (`F1 <= 0.85` — cassava, potato, wheat) | Hold for agronomist/inspector review before advising the farmer, even if Step 1 shows low pollution risk. |
![crop f1_scores](figures/f1_scores.png)
---

## 4. Pollution Audit Protocol

**Accepted False-Alarm Ratio & Tiered Queue:**

* **Immediate Dispatch (greater than or equal to 0.70):** Target greater than or equal to 0.80 precision, which accepts 1 false alarm for every 4 real catches (0.25 false alarms per real catch). We accept this tighter bar for physical dispatch so inspection teams do not burn field and lab budgets chasing clean plots—while explicitly accepting lower recall on borderline cases.
* **Secondary Review (0.30 to 0.69):** Rather than ignoring fields below 0.70, fields in this band go to desk verification and satellite/sensor cross-checking (accepting roughly 1 to 2 false alarms per real catch at approximately 0.33 to 0.50 precision) before committing a physical crew.

---

## 5. Known Failure Modes

Inspectors must account for two core system limitations during every physical visit:

- **Sensor & Feature Blindness:** The model only evaluates soil nutrients, pH, and climate baselines. It **cannot detect** heavy metals, industrial solvents, or novel agrochemicals that do not alter those specific columns.
  - *On-Site Check:* Visually inspect foliage for unexplained chlorosis/necrosis (discoloration), check irrigation/runoff water for sheen or odor, and note proximity to industrial drainage.
- **Stale Snapshot Lag:** The score reflects conditions on the date the soil data was logged, not real-time hazards.
  - *On-Site Check:* Confirm the date of the last physical sample on the dispatch sheet before arriving; if the farmer reports recent flooding, chemical application, or upstream construction since that date, collect fresh baseline samples regardless of the score.