---
title: "1️⃣2️⃣ Simple Linear Regression"
description: "Least‑squares line, R², residuals – theory from slides plus Python notebook practice."
slug: "12-simple-linear-regression"
sidebar_position: 12
---

# 1️⃣2️⃣ Simple Linear Regression

**Theory (Slides 55‑63)**

- The **simple linear regression** model: \( y = \beta_0 + \beta_1 x + \varepsilon \).
- **Least‑squares** estimate: minimise \( \sum_{i=1}^n (y_i - \hat y_i)^2 \).
- slope \( \hat\beta_1 = \frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sum (x_i-\bar x)^2} \), intercept \( \hat\beta_0 = \bar y - \hat\beta_1\bar x \).
- **R²** – proportion of variance in y explained by x: \( R^2 = 1 - \frac{SS_{res}}{SS_{tot}} \).
- **Residuals** – \( e_i = y_i - \hat y_i \); examine patterns for model inadequacy.

**What to do next**

1. Load `MLCourse/subset-small.tsv` (TSV with columns "Years Experience" and "Salary").
2. Use `numpy` to compute \( \hat\beta_1, \hat\beta_0 \) manually.
3. Plot the data points and the fitted line with `matplotlib` or `seaborn`.
4. Compute \( R^2 \) using `sklearn.metrics.r2_score`.
5. Print the residuals and look for any systematic pattern.

**Notebooks that reinforce this section**

- `MLCourse/LinearRegression.ipynb` – 12 cells with guided least‑squares and R² calculations.
- `MLCourse/Python101.ipynb` – early NumPy refresher.

**Data files used**

- `MLCourse/subset-small.tsv`
- `MLCourse/regression.txt` (for verification of coefficients)

---
## 🛠 Quick Exercise

Given the data points `(x, y) = [(1,2), (2,3), (3,5), (4,4), (5,6)]`:
- Compute the least‑squares slope and intercept manually.
- Plot the points and the fitted line.

*Slope ≈ 0.9, Intercept ≈ 1.4*  

---
## 📋 Quick Quiz

**Q1:** In the model \( y = \beta_0 + \beta_1 x + \varepsilon \), \( \beta_1 \) represents:  
A) The predicted value of y when x = 0  
B) The change in y for a one‑unit increase in x  
C) The total error term  
D) The coefficient of determination

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** R² = 0.85 means:  
A) 85% of the y variance is explained by the model  
B) The model predicts 85% of the y values correctly  
C) The slope is 85%  
D) The residuals are 85% of the total sum of squares

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

---
## 🔑 Key Takeaways

- \( \hat\beta_1 \) = covariance(x,y) / variance(x); \( \hat\beta_0 \) = \(\bar y - \hat\beta_1\bar x\).
- R² ranges from 0 (no explanatory power) to 1 (perfect fit).
- Always plot residuals; patterns indicate missing variables or nonlinearities.