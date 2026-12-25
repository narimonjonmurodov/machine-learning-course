---
title: "1️⃣9️⃣ Support Vector Machines"
description: "Maximum‑margin hyperplane, kernels, and practice on a simple dataset."
slug: "19-svm"
sidebar_position: 19
---

# 1️⃣9️⃣ Support Vector Machines

**Theory (Slides 117‑122)**

- **SVM** finds the hyperplane that maximises the margin between two classes.
- **Soft margin** – allows some misclassifications via penalty parameter C.
- **Kernel trick** – map data to higher dimensions without explicit computation:
  - Linear, Polynomial, RBF (Gaussian), Sigmoid.
- **Support vectors** – the data points that define the margin.

**What to do next**

1. Create a simple 2‑D binary dataset (e.g., circles and squares) with `make_blobs` from `sklearn`.
2. Train an `SVC` with `kernel='rbf'` and C=1.0.
3. Plot the decision boundary, margin, and support vectors using `matplotlib`.
4. Experiment with `kernel='linear'` and compare the margin width.
5. (Optional) Use `GridSearchCV` to tune C and gamma.

**Notebooks that reinforce this section**

- `MLCourse/SVC.ipynb` – 14 cells with guided SVM exercise.
- `MLCourse/KMeans.ipynb` – distance‑based methods for context.

**Data files used**

- No fixed dataset; the notebook synthesises a small 2‑D dataset.

---
## 🛠 Quick Exercise

Generate two concentric circles with `make_blobs(n_samples=50, centers=2, cluster_std=1.5, random_state=42)` and train an `SVC(kernel='rbf')`. Observe the decision boundary and support vectors.

---
## 📋 Quick Quiz

**Q1:** The kernel trick allows SVM to handle non‑linearly separable data by mapping it to:  
A) Higher dimensions  
B) Lower dimensions  
C) Feature scaling  
D) Normalisation

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** C (regularisation parameter) in SVM:  
A) Controls the margin width only  
B) Controls the trade‑off between margin size and classification error  
C) Is always set to 1  
D) Has no effect on the model

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- The RBF kernel can separate non‑linearly data; choose C and gamma via cross‑validation.
- Support vectors are the critical data points that define the decision boundary.
- Linear kernel is best when classes are separable by a straight line.