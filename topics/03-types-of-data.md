---
title: "3️⃣ Types of Data"
description: "Continuous, categorical, and mixed data types – with practice on real datasets."
slug: "03-types-of-data"
sidebar_position: 3
---

# 3️⃣ Types of Data

**Theory (Slides 5‑6)**

- **Continuous** – numeric values that can take any number within a range (e.g., height, price).
- **Categorical** – discrete labels (e.g., “yes/no”, “cat/dog/dog”). Includes binary and multi‑class.
- **Mixed** – datasets that combine both continuous and categorical columns.

**What to do next**

1. Load `MLCourse/house-votes-84.data.txt` in a notebook and use `pandas.read_csv` with `sep=','` to inspect the first 5 rows.
2. Identify which columns are continuous (e.g., “years of experience”) and which are categorical (e.g., “employed?”).
3. Do the same for `MLCourse/mammographic_masses.data.txt` – note the diagnosis column is binary (benign/malignant).

**Notebooks that reinforce this section**

- `MLCourse/CovarianceCorrelation.ipynb` – works with mixed data.
- `MLCourse/MeanMedianMode.ipynb` – demonstrates computing mean/median on continuous columns.

**Data files used**

- `MLCourse/house-votes-84.data.txt`
- `MLCourse/mammographic_masses.data.txt`

---
## 🛠 Quick Exercise

Load the Titanic dataset (you can use `seaborn.load_dataset('titanic')`) and create a new column `is_adult` that is `True` if `age >= 18`.

*Expected: a DataFrame with a new boolean column.*  

---
## 📋 Quick Quiz

**Q1:** Which of the following is a **categorical** variable?  
A) `height` in centimeters  
B) `gender` (male/female)  
C) `temperature` in Celsius  
D) `price` of a house

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** A dataset with 3 numeric columns and 1 text column is called:  
A) Continuous  
B) Mixed  
C) Discrete  
D) Binary

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Always check `df.dtypes` after reading a CSV – pandas may infer types incorrectly if missing values are present.
- Continuous data can be used for mean/std calculations; categorical data mode is more appropriate.
- Mixed datasets require encoding (one‑hot, label encoding) before many ML algorithms.