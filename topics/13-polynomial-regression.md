---
title: "1️⃣3️⃣ Polynomial Regression"
description: "Fitting curved relationships – polynomial degree, overfitting, and evaluation."
slug: "13-polynomial-regression"
sidebar_position: 13
---

# 1️⃣3️⃣ Polynomial Regression

**Theory (Slides 64‑67)**

- When a straight line isn’t enough, fit a polynomial: \( y = \beta_0 + \beta_1 x + \beta_2 x^2 + \dots + \beta_d x^d + \varepsilon \).
- **Degree d** controls flexibility: low d → underfitting, high d → overfitting.
- **Feature scaling** is important when d > 1 (otherwise gradient descent oscillates).
- **Adjusted R²** and cross‑validation help pick the right degree.

**What to do next**

1. Load `MLCourse/subset-small.tsv`.
2. Create polynomial features up to degree 3 using `sklearn.preprocessing.PolynomialFeatures`.
3. Fit a linear regression on the transformed features.
4. Plot the original data points and the polynomial curve.
5. Compute R² on a hold‑out set; compare degree 1 (linear) vs. degree 3.

**Notebooks that reinforce this section**

- `MLourse/PolynomialRegression.ipynb` – 12 cells guiding polynomial fits.
- `MLourse/LinearRegression.ipynb` – simple‑regression foundation.

**Data files used**

- `MLCourse/subset-small.tsv`

---
## 🛠 Quick Exercise

Load `MLCourse/subset-small.tsv`, generate polynomial features of degree 2, and fit a regression model. Compare the R² of the linear model vs. the polynomial model.

---
## 📋 Quick Quiz

**Q1:** Increasing polynomial degree always improves R² on the training data:  
A) True  
B) False

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong> – on training data, higher degree can only increase or keep R² the same.</details>

**Q2:** To avoid overfitting in polynomial regression, you should:  
A) Use the highest possible degree  
B) Use cross‑validation to select the smallest degree with good validation R²  
C) Always use degree 5  
D) Remove the intercept term

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Higher degree → more flexible model, but risk of overfitting.
- Always evaluate on validation/test data, not just training R².
- Feature scaling (e.g., StandardScaler) is crucial when degree > 1.