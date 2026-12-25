---
title: "1️⃣6️⃣ K‑Means Clustering"
description: "Partitional clustering – algorithm, choosing K, and practice on MovieLens data."
slug: "16-k-means-clustering"
sidebar_position: 16
---

# 1️⃣6️⃣ K‑Means Clustering

**Theory (Slides 90‑95)**

- **K‑means** partitions n points into K clusters by minimising the within‑cluster sum of squares (WCSS).
- **Algorithm**: initialise centroids (random or K-means++), assign points to nearest centroid, recompute centroids, repeat until convergence.
- **Choosing K**: Elbow method (plot WCSS vs. K), Silhouette score, Gap statistic.
- Output: cluster labels and final centroid coordinates.

**What to do next**

1. Load `MLCourse/ml-100k/u.data` (user‑movie rating matrix) and construct a user‑item rating table.
2. Standardise the features (zero mean, unit variance).
3. Use `sklearn.cluster.KMeans` with `n_init='auto'` and plot the Elbow curve (WCSS for K = 1‑10).
4. Pick the "elbow" K and assign each user a cluster label.
5. Optionally evaluate clusters by examining average ratings per cluster.

**Notebooks that reinforce this section**

- `MLCourse/KMeans.ipynb` – 8 cells with guided clustering.
- `MLourse/CovarianceCorrelation.ipynb` – briefly shows distance metrics.

**Data files used**

- `MLCourse/ml-100k/u.data`
- `MLourse/ml-100k/u.item` (movie titles for interpretation)

---
## 🛠 Quick Exercise

Load `ml-100k/u.data`, create a user‑item matrix, standardise, and run KMeans with K=3. Show the cluster labels for the first 5 users.

---
## 📋 Quick Quiz

**Q1:** K‑means requires:  
A) Categorical data  
B) Numeric data only  
C) Text data  
D) Image data

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** The "elbow method" plots:  
A) Accuracy vs. K  
B) WCSS (Within‑Cluster Sum of Squares) vs. K  
C) Precision vs. Recall  
D) Loss vs. Epochs

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- K‑means partitions data into K clusters by minimising WCSS.
- The elbow (or Silhouette) helps choose K objectively.
- K‑means is not suitable for categorical data; use K‑modes or other variants.