---
title: "2️⃣3️⃣ Deep‑Learning Prerequisites"
description: "Math fundamentals before neural networks – linear algebra, calculus, and probability."
slug: "23-deep-learning-prereqs"
sidebar_position: 23
---

# 2️⃣3️⃣ Deep‑Learning Prerequisites

**Theory (Slides 274‑275)**

- **Linear algebra basics**: matrices, vectors, matrix multiplication, transpose, inverse, determinant.
- **Calculus**: derivatives, partial derivatives, gradient, chain rule – how gradients flow through layers.
- **Probability**: random variables, expectation, variance, and the Gaussian (normal) distribution.
- **Why it matters**: neural‑network training is essentially repeated gradient‑descent optimisation; understanding the math helps debug vanishing/exploding gradients.

**What to do next**

1. Import `numpy` and verify matrix multiplication: `np.dot(A, B)`.
2. Compute the gradient of \(f(x) = x^2\) analytically (df/dx = 2x) and numerically with a tiny perturbation.
3. Sample 1000 values from a normal distribution (`np.random.randn`) and compute the sample mean and variance – compare to the theoretical values (mean = 0, var = 1).

**Notebooks that reinforce this section**

- `MLCourse/Python101.ipynb` – early cells touch NumPy arrays; no deep‑learning specific code.
- `MLourse/TensorFlow.ipynb` – later sections assume these prerequisites.

**Data files used**

- None required for the conceptual review; you’ll apply these ideas when training models.

---
## 🛠 Quick Exercise

Verify the chain rule: given \(z = x \cdot y\), compute \(\frac{\partial z}{\partial x} = y\) and \(\frac{\partial z}{\partial y} = x\) analytically, then test numerically with small perturbations of x and y.

---
## 📋 Quick Quiz

**Q1:** The **chain rule** in deep learning is essential because:  
A) It allows computation of gradients through multiple layers  
B) It speeds up matrix multiplication  
C) It normalises the activations  
D) It prevents overfitting

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** Vanishing gradients occur when:  
A) Gradients become very large  
B) Gradients vanish (approach 0) as they backpropagate through many layers  
C) The learning rate is too high  
D) The activation function is ReLU

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Linear algebra (matrices, transposes, inverses) is the language of neural networks.
- The chain rule is the "backpropagation engine" – each layer’s gradient is the product of downstream gradients and local derivatives.
- Probability concepts (expectation, variance) underpin loss functions and evaluation metrics.