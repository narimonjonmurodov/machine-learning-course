---
title: "5️⃣ Standard Deviation & Variance"
description: "Measures of spread – formulas, intuition, and practice with NumPy/Pandas on real data."
slug: "05-std-dev-variance"
sidebar_position: 5
---

# 5️⃣ Standard Deviation & Variance

**Theory (Slides 17‑18)**

- **Variance** – average of squared deviations from the mean; units².
- **Standard Deviation** – square root of variance; same units as the original data.
- Why both matter: variance for mathematical work, std‑dev for interpretation.
- Population vs. sample formulas (ddof=1).

**What to do next**

1. Load `MLCourse/PastHires.csv` into Pandas.
2. Compute the variance and standard deviation of "Years Experience".
3. Compare the result for the full dataset vs. a random 70 % subsample – discuss why they differ.

**Notebooks that reinforce this section**

- `MLCourse/StdDevVariance.ipynb` – 7 cells with guided exercises.
- `MLourse/Python101.ipynb` – early NumPy intro.

**Data files used**

- `MLCourse/PastHires.csv`

---
## 🛠 Quick Exercise

Given the dataset `[4, 8, 6, 5, 3]`:
- Compute the population variance and standard deviation.
- Compute the sample variance and standard deviation (use ddof=1).

*Population: var≈5.7, std≈2.39; Sample: var≈7.0, std≈2.65*  

---
## 📋 Quick Quiz

**Q1:** What does `ddof=1` stand for in `np.std(data, ddof=1)`?  
A) Degree of freedom – 1  
B) Delta degree of freedom  
C) Data set size minus 1  
D) Default deviation offset

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong> – it corrects the bias in the variance estimate for a sample.</details>

**Q2:** Which of the following statements is **false**?  
A) Standard deviation is the square root of variance.  
B) Variance has the same units as the data.  
C) A larger variance means the data is more spread out.  
D) Population variance uses ddof=1.

<details><summary>Click to reveal the answer</summary><strong>Answer: D</strong> – population variance uses ddof=0 (or divides by N).</details>

---
## 🔑 Key Takeaways

- Variance units are squared; standard deviation returns to the original units.
- Always specify `ddof=1` when working with a sample to get an unbiased estimate.
- A small std‑dev means data points cluster close to the mean; a large one means they’re spread out.