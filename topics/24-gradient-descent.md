---
title: "2️⃣4️⃣ Gradient Descent"
description: "Optimisation core – batch, stochastic, mini‑batch, learning‑rate schedules, and practice."
slug: "24-gradient-descent"
sidebar_position: 24
---

# 2️⃣4️⃣ Gradient Descent

**Theory (Slides 275‑279)**

- **Goal** – minimise a differentiable loss function \(L(\theta)\) by iteratively updating \(\theta \leftarrow \theta - \alpha \nabla L(\theta)\).
- **Batch GD** – use the full dataset gradient; stable but slow for large n.
- **Stochastic GD (SGD)** – one sample per update; noisy but fast, can escape shallow local minima.
- **Mini‑batch GD** – compromise: batch size 32‑256; widely used in deep learning.
- **Learning‑rate schedules**: constant, stepwise decay, exponential decay, cosine annealing.
- **Momentum** and **Nesterov momentum** accelerate convergence in ravine directions.
- **Adam** – adaptive moment estimation; default choice for most DL models.

**What to do next**

1. Initialise a random weight vector \(\theta \in \mathbb{R}^3\).
2. Define a simple loss: \(L(\theta) = \frac{1}{2}\sum_{i=1}^3 (\theta_i - 5)^2\) (convex bowl).
3. Implement vanilla SGD: loop over 100 iterations, update with learning rate 0.1.
4. Repeat with Momentum (β=0.9) and plot the parameter path.
5. Implement Adam (β1=0.9, β2=0.999, ε=1e‑8) and compare convergence speed.

**Notebooks that reinforce this section**

- `MLourse/Keras.ipynb` – contains a training loop demo (section on optimisers).
- `MLourse/LinearRegression.ipynb` – simple GD illustration.

**Data files used**

- No fixed dataset; you’ll synthesise a small vector for the exercise.

---
## 🛠 Quick Exercise

Implement a training loop for 50 steps on \(L(\theta) = (\theta - 3)^2\) with:
- Vanilla SGD (lr=0.1)
- Momentum (lr=0.1, β=0.9)
- Adam (lr=0.01, β1=0.9, β2=0.999)

Report the final θ for each method.

---
## 📋 Quick Quiz

**Q1:** Mini‑batch GD uses a batch size typically between:  
A) 1 and 10  
B) 32 and 256  
C) 1000 and 5000  
D) the entire dataset

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Adam combines which two techniques?  
A) Momentum and RMSprop  
B) Gradient clipping and dropout  
C) L1 regularisation and early stopping  
D) Batch normalisation and residual connections

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

---
## 🔑 Key Takeaways

- Batch GD: stable, slow; good for small datasets or when you need exact gradients.
- SGD: noisy, fast; can help escape shallow local minima.
- Mini‑batch GD: the de facto choice for deep learning; balances speed and stability.
- Adam adapts the learning rate per parameter; default for most DL optimisation.
- Momentum/Nesterov accelerate convergence in ravine‑shaped loss landscapes.