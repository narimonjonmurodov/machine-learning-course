---
title: "2️⃣5️⃣ Introduction to TensorFlow"
description: "TensorFlow basics – graphs, sessions, placeholders, and a simple linear model."
slug: "25-intro-tf"
sidebar_position: 25
---

# 2️⃣5️⃣ Introduction to TensorFlow

**Theory (Slides 294‑302)**

- **TensorFlow** computational graph: nodes = operations, edges = tensors (multi‑dimensional arrays).
- **Placeholder** – feed input data at runtime via `feed_dict`.
- **Variable** – trainable parameters that persist across runs.
- **Session** – executes the graph; `sess.run()` evaluates tensors.
- **Simple linear model**: \( \hat y = Wx + b \) with trainable \(W, b\).

**What to do next**

1. Import `tensorflow as tf` and `numpy as np`.
2. Create placeholders `x` and `y` for input/output data.
3. Initialise `W` and `b` as `tf.Variable`.
4. Define the linear model `y_hat = W * x + b`.
5. Mean‑squared‑error loss: `loss = tf.reduce_mean(tf.square(y_hat - y))`.
6. Use a `tf.train.GradientDescentOptimizer` with learning rate 0.01 to minimise the loss.
7. Initialise variables and run 200 training steps on synthetic data (`x = np.random.randn(100); y = 3*x + 2 + np.random.randn(100)`).
8. Print the final `W` and `b` – they should be close to 3 and 2.

**Notebooks that reinforce this section**

- `MLourse/TensorFlow.ipynb` – 28 cells walking through the above steps and adding a two‑layer MLP.
- `MLourse/Keras.ipynb` – higher‑level TF/Keras wrapper.

**Data files used**

- Synthetic data generated in the notebook (no external file required).

---
## 🛠 Quick Exercise

Build the linear model from scratch in eager TF2 (no `Session` needed):
```python
import tensorflow as tf
import numpy as np

x = tf.constant(np.random.randn(100))
y = tf.constant(3*x + 2 + np.random.randn(100))

W = tf.Variable(tf.random.normal(()))
b = tf.Variable(tf.random.normal())

for i in range(200):
    with tf.GradientTape() as tape:
        y_hat = W * x + b
        loss = tf.reduce_mean(tf.square(y_hat - y))
    dW, db = tape.gradient(loss, [W, b])
    W.assign_sub(0.01 * dW)
    b.assign_sub(0.01 * db)

print("W ≈", W.numpy(), "| b ≈", b.numpy())
```
*Expected: W ≈ 3.0, b ≈ 2.0*  

---
## 📋 Quick Quiz

**Q1:** In TensorFlow 2.x, eager mode is **default**, meaning you don’t need an explicit `Session` to evaluate operations:  
A) True  
B) False

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** A `tf.Placeholder` is used to:  
A) Store trainable parameters  
B) Feed input data at runtime via `feed_dict`  
C) Initialise variables  
D) Compute gradients

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- TF2 eager mode eliminates the need for explicit `Session`; operations evaluate immediately.
- `tf.Variable` holds trainable parameters that persist across runs.
- `tf.placeholder` (still supported for legacy) feeds data via `feed_dict`.
- Simple linear model: \( \hat y = Wx + b \) with MSE loss and GD optimizer.