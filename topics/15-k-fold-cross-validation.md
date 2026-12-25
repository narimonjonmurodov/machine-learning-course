---
title: "1️⃣5️⃣ K‑Fold Cross‑Validation"
description: "Evaluating model generalisation – K‑fold procedure, code, and interpretation."
slug: "15-k-fold-cross-validation"
sidebar_position: 15
---

# 1️⃣5️⃣ K‑Fold Cross‑Validation

**Theory (Slides 82‑86)**

- **K‑fold CV** split the data into K equal parts (folds). K‑1 folds are used for training, the remaining fold for testing; this rotates so every fold serves as test set once.
- **Cross‑validated score** is the average of the K test‑set metrics.
- Common choices: K = 5 or K = 10; leave‑one‑out (LOOCV) when n is very small.
- Why CV matters: gives a less biased estimate of test error than a single train/test split.

**What to do next**

1. Load `MLCourse/subset-small.tsv`.
2. Use `sklearn.model_selection.cross_val_score` with a `LinearRegression` estimator and `scoring='r2'`, with K = 5.
3. Print the 5 R² scores and their mean/std.
4. Repeat with K = 10 and compare the variance of the scores.
5. Discuss: why does the mean stay roughly the same but the std differ?

**Notebooks that reinforce this section**

- `MLCourse/KFoldCrossValidation.ipynb` – 15 cells with guided K‑fold exercises.
- `MLourse/LinearRegression.ipynb` – simple‑regression foundation.

**Data files used**

- `MLCourse/subset-small.tsv`

---
## 🛠 Quick Exercise

Run `cross_val_score(LinearRegression(), X=subset_small, y=None, cv=10, scoring='r2')` on `MLCourse/subset-small.tsv`. Report the mean and standard deviation of the 10 R² scores.

---
## 📋 Quick Quiz

**Q1:** In K‑fold cross‑validation with K=5, how many samples are used for training in each fold?  
A) 4/5 of the data  
B) 1/5 of the data  
C) All data  
D) Depends on the split method

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** LOOCV is a special case of K‑fold CV where K equals:  
A) 2  
B) 5  
C) the number of samples n  
D) 10

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

---
## 🔑 Key Takeaways

- K‑fold CV gives a less biased estimate of generalization error than a single train/test split.
- Typical K values are 5 or 10; LOOCV (K=n) is used when n is very small.
- The mean of the CV scores is your estimate of model performance; the std gives you an idea of stability.