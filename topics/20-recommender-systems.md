---
title: "2️⃣0️⃣ Recommender Systems"
description: "User‑based and item‑based collaborative filtering, with MovieLens practice."
slug: "20-recommender-systems"
sidebar_position: 20
---

# 2️⃣0️⃣ Recommender Systems

**Theory (Slides 122‑135)**

- **Collaborative filtering (CF)** – recommendations based on similarity between users or items.
- **User‑based CF**: find users similar to the active user, predict rating = weighted average of their ratings.
- **Item‑based CF**: compute item‑item similarity; more stable because item similarities change slowly.
- **Similarity measures**: Pearson correlation, Cosine similarity, adjusted cosine.
- **Sparsity** – real‑world rating matrices are very sparse; techniques include bias terms (global, user, item).

**What to do next**

1. Load `MLCourse/ml-100k/u.data` (user‑movie ratings) and `ml-100k/u.item` (movie titles).
2. Build a user‑item matrix (rows = users, columns = movies, values = ratings).
3. Compute item‑item Pearson correlation using `pandas.DataFrame.corr(method='pearson')`.
4. For a target user, find the K most similar items the user has rated, then predict the rating for an unrated item.
5. Evaluate with RMSE on a held‑out set (you can use `surprise` library's `accuracy.rmse`).

**Notebooks that reinforce this section**

- `MLourse/ItemBasedCF.ipynb` – 22 cells with guided item‑based CF.
- `MLourse/SimilarMovies.ipynb` – 25 cells that extend the approach to movie titles.

**Data files used**

- `MLCourse/ml-100k/u.data`
- `MLourse/ml-100k/u.item`

---
## 🛠 Quick Exercise

Build a user‑item matrix from `ml-100k/u.data`, compute item‑item correlation, and predict the rating User 1 would give Movie A (choose an unrated item based on similar items).

---
## 📋 Quick Quiz

**Q1:** User‑based collaborative filtering predicts a rating by taking a weighted average of:  
A) All users' ratings for the same item  
B) Similar users' ratings for the same item  
C) The global mean rating only  
D) The item's popularity rank

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Item‑based CF is often preferred over user‑based CF because:  
A) It is computationally faster  
B) Item similarities are more stable over time  
C) It requires less data  
D) Both B and C

<details><summary>Click to reveal the answer</summary><strong>Answer: D</strong></details>

---
## 🔑 Key Takeaways

- CF finds patterns of ratings between users or items.
- Item‑based CF is generally more stable because item preferences change slower than user preferences.
- Sparsity is a major challenge; bias terms (global, user, item) help mitigate it.
- RMSE (root‑mean‑square error) is the standard evaluation metric for rating prediction.