---
title: "1️⃣8️⃣ Ensemble & Boosting"
description: "Random forests, XGBoost, and gradient boosting – theory and practice."
slug: "18-ensemble-boosting"
sidebar_position: 18
---

# 1️⃣8️⃣ Ensemble & Boosting

**Theory (Slides 107‑117)**

- **Ensemble learning** – combine multiple weak learners to obtain a stronger model.
- **Bagging** (e.g., Random Forest) – train each model on a bootstrap sample; aggregate predictions by voting (classification) or averaging (regression).
- **Boosting** – sequentially train models, each correcting the errors of the previous ones; examples: AdaBoost, Gradient Boosting Machine (GBM), XGBoost, LightGBM, CatBoost.
- **XGBoost** key features: regularisation (L1/L2), tree pruning, sparsity-aware splitting, parallel tree construction.
- **Variable importance** – gain, split count, or SHAP-based importance.

**What to do next**

1. Load `MLCourse/subset-small.tsv`.
2. Train a `RandomForestRegressor` (n_estimators=100) to predict the target column; print `feature_importances_`.
3. Train an `XGBRegressor` (default params) on the same data; compare R² and feature importances.
4. (Optional) Tune `max_depth` and `learning_rate` with 3‑fold CV.

**Notebooks that reinforce this section**

- `MLCourse/XGBoost.ipynb` – 17 cells introducing XGBoost basics.
- `MLourse/TransferLearning.ipynb` – briefly shows boosted models for fine‑tuning.
- `MLourse/MultipleRegression.ipynb` – baseline linear model for comparison.

**Data files used**

- `MLCourse/subset-small.tsv`

---
## 🛠 Quick Exercise

Train a `RandomForestRegressor` (n_estimators=100) on `MLCourse/subset-small.tsv` and print the top 3 feature importances. Then train an `XGBRegressor` (default params) on the same data and compare the importances.

---
## 📋 Quick Quiz

**Q1:** Bagging (e.g., Random Forest) trains each model on:  
A) The full dataset  
B) A bootstrap sample  
C) A fixed subset  
D) Randomly selected features only

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** XGBoost’s regularisation term helps prevent:  
A) Underfitting  
B) Overfitting  
C) Slow convergence  
D) Data leakage

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Bagging reduces variance by averaging multiple independently trained models.
- Boosting reduces bias by sequentially correcting previous errors.
- XGBoost adds L1/L2 regularisation, tree pruning, and parallelisation for speed and stability.
- Feature importance can be measured by gain, split count, or SHAP values.