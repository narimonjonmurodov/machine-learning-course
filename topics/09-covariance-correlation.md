---
title: "9️⃣ Covariance & Correlation"
description: "Measuring joint variability – covariance, Pearson r, and practice on MovieLens data."
slug: "09-covariance-correlation"
sidebar_position: 9
---

# 9️⃣ Covariance & Correlation

**Theory (Slides 40‑46)**

- **Covariance** – measures how two variables change together; units are product of the two variables' units.
- **Pearson correlation (r)** – standardized covariance; always between –1 and +1.
- Interpretation: r > 0 → positive linear relationship; r < 0 → negative; |r| ≈ 1 → strong linear.
- Correlation ≠ causation.

**What to do next**

1. Load `MLCourse/ml-100k/u.data` (MovieLens 100k ratings) and `ml-100k/u.item`.
2. Use Pandas to compute the covariance matrix of the rating columns.
3. Compute Pearson r between two movie IDs and interpret the strength.

**Notebooks that reinforce this section**

- `MLCourse/CovarianceCorrelation.ipynb` – 15 cells with guided exercises.
- `MLourse/MeanMedianMode.ipynb` – briefly shows covariance on toy data.

**Data files used**

- `MLCourse/ml-100k/u.data`
- `MLCourse/ml-100k/u.item`

---
## 🛠 Quick Exercise

Load `ml-100k/u.data` into a Pandas DataFrame (columns: userId, movieId, rating, timestamp). Compute the Pearson correlation matrix and display the top 5 highest positive correlations.

---
## 📋 Quick Quiz

**Q1:** Which of the following statements about Pearson r is **false**?  
A) r ranges from –1 to +1  
B) r measures only linear relationships  
C) r = 0 implies no relationship at all (causal or otherwise)  
D) r is unaffected by changes in scale or location

<details><summary>Click to reveal the answer</summary><strong>Answer: D</strong> – r is scale‑invariant (changing units doesn't change r), but it IS affected by linear transformations that change the direction of the relationship.</details>

**Q2:** If covariance between X and Y is 12, and SD(X)=3, SD(Y)=4, what is r?  
A) 1  
B) 0.5  
C) 0.8  
D) 2

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong> – r = cov/(sdX*sdY) = 12/(3*4) = 1.</details>

---
## 🔑 Key Takeaways

- Always visualize scatter plots before interpreting r; outliers can distort it.
- Correlation does **not** imply causation.
- Use centred (mean‑subtracted) data for covariance; use Pearson r for standardized comparison.