---
title: "8️⃣ Percentiles & Moments"
description: "Percentiles, quartiles, skewness, kurtosis – formulas and notebook practice."
slug: "08-percentiles-moments"
sidebar_position: 8
---

# 8️⃣ Percentiles & Moments

**Theory (Slides 29‑36)**

- **Percentile** – value below which x % of observations fall (e.g., median = 50th percentile).
- **Quartiles** – 25th, 50th, 75th percentiles; inter‑quartile range (IQR = Q3‑Q1).
- **Moments**: 
  - 1st moment = mean.
  - 2nd central moment = variance.
  - 3rd standardized moment = skewness (asymmetry).
  - 4th standardized moment = kurtosis (tailedness).
- How moments relate to PDF shape (symmetry vs. tails).

**What to do next**

1. Load `MLCourse/mammographic_masses.data.txt`.
2. Use `np.percentile(data, [25,50,75])` to compute quartiles.
3. Compute skewness (`stats.skew`) and kurtosis (`stats.kurtosis`) and interpret: positive skew → right‑tail heavy; kurtosis > 3 → heavier tails than normal.

**Notebooks that reinforce this section**

- `MLCourse/Moments.ipynb` – 14 cells on moments, skew, kurtosis.
- `MLourse/Percentiles.ipynb` – 8 cells with percentile exercises.

**Data files used**

- `MLCourse/mammographic_masses.data.txt`

---
## 🛠 Quick Exercise

Given the sorted list `[12, 15, 18, 22, 24, 28, 30, 35, 40]`:
- Find the median, Q1, Q3, and IQR.
- If a new value `100` is added, how do Q1 and Q3 change?

*Median=24, Q1=18, Q3=35, IQR=17; Q1 stays 18, Q3 becomes (35+100)/2=67.5 (or interpolated).*

---
## 📋 Quick Quiz

**Q1:** The **50th percentile** is also called the:  
A) Mean  
B) Median  
C) Mode  
D) Range

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** **Skewness** measures:  
A) The spread of the data  
B) The asymmetry of the distribution  
C) The peakedness of the distribution  
D) The number of modes

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- IQR is robust to outliers; use it for skewed data.
- Positive skew: right tail is longer; negative skew: left tail is longer.
- Kurtosis > 3 indicates heavier tails than a normal distribution; < 3 indicates lighter tails.