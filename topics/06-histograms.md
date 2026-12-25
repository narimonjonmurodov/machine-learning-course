---
title: "6️⃣ Histograms"
description: "Visualizing distributions with histograms – Seaborn/Matplotlib practice."
slug: "06-histograms"
sidebar_position: 6
---

# 6️⃣ Histograms

**Theory (Slides 18‑22)**

- A histogram groups numeric data into bins and shows the frequency (count) in each bin.
- Choosing the number of bins: Sturges, Freedman‑Diaconis, or visual inspection.
- Relates to probability density: the area of all bars = 1 when normalized.

**What to do next**

1. Load `MLCourse/PastHires.csv`.
2. Using Seaborn (`sns.histplot`), plot a histogram of "Years Experience" with `kde=True` to see the density curve.
3. Experiment with `bins='auto'` and `bins=10` – describe how the shape perception changes.

**Notebooks that reinforce this section**

- `MLCourse/Seaborn.ipynb` – contains a dedicated histogram cell (cell ~20).
- `MLourse/Python101.ipynb` – introduces Matplotlib pyplot.

**Data files used**

- `MLCourse/PastHires.csv`

---
## 🛠 Quick Exercise

Load `MLCourse/PastHires.csv` and create a histogram of "Salary" with 5 bins and a KDE overlay. Note the skewness.

---
## 📋 Quick Quiz

**Q1:** What does a histogram show?  
A) The exact values of each data point  
B) The frequency of data within intervals (bins)  
C) The correlation between two variables  
D) The mean and median of the dataset

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Which of the following is **not** a common method for choosing the number of bins?  
A) Sturges' formula  
B) Freedman‑Diaconis rule  
C) Square‑root choice  
D) Z-score normalization

<details><summary>Click to reveal the answer</summary><strong>Answer: D</strong></details>

---
## 🔑 Key Takeaways

- Histograms reveal the shape of the distribution (symmetric, skewed, bimodal).
- KDE (Kernel Density Estimate) smooths the histogram to show the underlying density.
- Choose bin count carefully: too few hides detail, too many introduces noise.