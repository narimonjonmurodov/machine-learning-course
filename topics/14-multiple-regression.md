---
title: "1️⃣4️⃣ Multiple Regression"
description: "Multiple predictors, interpretation of coefficients, and practice on the voting dataset."
slug: "14-multiple-regression"
sidebar_position: 14
---

# 1️⃣4️⃣ Multiple Regression

**Theory (Slides 72‑85)**

- Model: \( y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_p x_p + \varepsilon \).
- Each \( \beta_j \) is the change in y for a one‑unit increase in \( x_j \) **holding all other predictors fixed**.
- **Multicollinearity** – when predictors are highly correlated; inflates variance of coefficients.
- **Adjusted R²** penalises adding useless predictors.
- **F‑test** for overall model significance.

**What to do next**

1. Load `MLCourse/house-votes-84.data.txt` (binary/categorical voting records).
2. Encode categorical columns with one‑hot encoding (`pandas.get_dummies`).
3. Fit a `LinearRegression` model to predict a chosen binary outcome (e.g., "tax‑reform‑handicapped‑infants") using all other features.
4. Print coefficients, note which are statistically significant (t‑test p‑value).
5. Compute Adjusted R² and interpret.

**Notebooks that reinforce this section**

- `MLourse/MultipleRegression.ipynb` – 13 cells with guided multiple‑regression on the votes dataset.
- `MLourse/LinearRegression.ipynb` – simple‑regression foundation.

**Data files used**

- `MLCourse/house-votes-84.data.txt`
- `MLourse/house-votes-84.names.txt` (for column descriptions)

---
## 🛠 Quick Exercise

Load `MLourse/house-votes-84.data.txt`, one‑hot encode all categorical columns, and fit a linear regression to predict the column "handicapped-infants". Report the top 3 most positive and most negative coefficients.

---
## 📋 Quick Quiz

**Q1:** In multiple regression, if two predictors are highly correlated, this problem is called:  
A) Overfitting  
B) Heteroscedasticity  
C) Multicollinearity  
D) Autocorrelation

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

**Q2:** Adjusted R²:  
A) Always increases when a new predictor is added  
B) Always decreases when a new predictor is added  
C) Increases only if the new predictor improves the model more than would be expected by chance  
D) Equals R² for simple linear regression

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

---
## 🔑 Key Takeaways

- One‑hot encode categorical predictors before fitting OLS regression.
- Multicollinearity inflates coefficient variances; check with VIF (variance inflation factor).
- Adjusted R² penalises irrelevant predictors; use it for model comparison.