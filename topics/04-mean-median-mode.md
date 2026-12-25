---
title: "4️⃣ Mean, Median & Mode"
description: "Measures of central tendency – formulas, when to use each, and practice with NumPy/Pandas."
slug: "04-mean-median-mode"
sidebar_position: 4
---

# 4️⃣ Mean, Median & Mode

**Theory (Slides 12‑13)**

- **Mean** – arithmetic average; sensitive to outliers.
- **Median** – middle value when sorted; robust to outliers.
- **Mode** – most frequent value; useful for categorical data.
- Relationships: for symmetric distributions mean ≈ median ≈ mode; for skewed distributions they diverge.

**What to do next**

1. Load `MLCourse/subset-small.tsv` (tab‑separated) into a Pandas DataFrame.
2. Compute the mean, median, and mode of the "Experience" column.
3. Add a new column that flags whether a row's experience is above or below the mean.

**Notebooks that reinforce this section**

- `MLCourse/MeanMedianMode.ipynb` – 18 cells with exercises on central tendency.
- `MLCourse/Python101.ipynb` – early cells introduce NumPy mean/std.

**Data files used**

- `MLCourse/subset-small.tsv`
- `MLCourse/regression.txt` (for later regression examples)

---
## 🛠 Quick Exercise

Given the list `[4, 8, 6, 5, 3, 8, 9]`:
- Compute the mean, median, and mode manually (no Python required).
- Which measure is most affected if you change the `9` to `100`?

*Answers: mean≈6.43, median=6, mode=8; mean is heavily affected by the outlier.*  

---
## 📋 Quick Quiz

**Q1:** Which measure of central tendency is **robust** to outliers?  
A) Mean  
B) Median  
C) Mode  
D) All of the above

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** The **mode** is most useful for which type of data?  
A) Continuous numeric  
B) Categorical  
C) Date/time  
D) All types

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- For symmetric distributions, mean ≈ median ≈ mode.
- Median is the go‑to measure when outliers are present.
- Mode is the only measure that can be used for nominal categorical data.