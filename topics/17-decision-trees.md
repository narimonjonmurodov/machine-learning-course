---
title: "1️⃣7️⃣ Decision Trees"
description: "Tree‑based classification & regression – theory, split criteria, and practice."
slug: "17-decision-trees"
sidebar_position: 17
---

# 1️⃣7️⃣ Decision Trees

**Theory (Slides 99‑107)**

- A **decision tree** recursively splits the data into subsets based on feature values that maximise information gain (classification) or minimise variance (regression).
- **Split criteria**: 
  - Classification: Gini impurity or entropy (information gain).
  - Regression: reduction in MSE.
- **Pruning** – stopping early or post‑pruning to avoid overfitting.
- Output: a tree structure that can be traversed end‑to‑end for a prediction.

**What to do next**

1. Load `MLCourse/mammographic_masses.data.txt`.
2. Encode the diagnosis column (benign = 1, malignant = 0) and the remaining numeric features.
3. Train a `DecisionTreeClassifier` (or `DecisionTreeRegressor` if you treat the target as continuous).
4. Visualise the tree with `sklearn.tree.plot_tree` (limit depth=3 for readability).
5. Compute accuracy on a 70/30 train/test split.

**Notebooks that reinforce this section**

- `MLourse/DecisionTree.ipynb` – 18 cells with guided tree building and pruning.
- `MLourse/MeanMedianMode.ipynb` – earlier numeric exercises.

**Data files used**

- `MLCourse/mammographic_masses.data.txt`

---
## 🛠 Quick Exercise

Train a `DecisionTreeClassifier` on the first 20 rows of `mammographic_masses.data.txt` with `max_depth=3`. Export the tree diagram using `sklearn.tree.export_text`.

*Expected: a human‑readable tree with at most 3 levels.*  

---
## 📋 Quick Quiz

**Q1:** Which split criterion is used for classification trees by default?  
A) Mean Squared Error  
B) Gini Impurity  
C) Cross‑Entropy  
D) Variance Reduction

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Pruning a decision tree is primarily intended to:  
A) Increase training accuracy  
B) Reduce overfitting  
C) Speed up computation  
D) Handle missing values

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Decision trees are easy to interpret but can overfit when deep; pruning or `max_depth` mitigates this.
- Gini impurity measures how often a randomly chosen element would be incorrectly labeled.
- Entropy information gain measures the reduction in uncertainty after a split.