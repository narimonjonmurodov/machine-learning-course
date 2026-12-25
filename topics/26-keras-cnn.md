---
title: "2️⃣6️⃣ Keras – Convolutional Neural Networks"
description: "Image classification with Keras Sequential API, CNN layers, and practice on Fashion‑MNIST."
slug: "26-keras-cnn"
sidebar_position: 26
---

# 2️⃣6️⃣ Keras – CNNs

**Theory (Slides 302‑311)**

- **Convolutional layer** (`Conv2D`) extracts spatial features via learnable filters.
- **Pooling layer** (`MaxPooling2D`) reduces spatial size, retains strongest activations.
- **Stack**: Conv → Activation → Pool → (optional Conv) → Flatten → Dense.
- **Compilation**: loss (e.g., `sparse_categorical_crossentropy`), optimizer (`adam`), metrics (`accuracy`).
- **Transfer learning** – pre‑trained weights (ImageNet) can be fine‑tuned.

**What to do next**

1. Load Fashion‑MNIST (`tf.keras.datasets.fashion_mnist`) or use the GAN notebook’s dataset.
2. Normalise pixel values to [0,1].
3. Build a `Sequential` model:
   - `Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1))`
   - `MaxPooling2D((2,2))`
   - `Conv2D(64, (3,3), activation='relu')`
   - `MaxPooling2D((2,2))`
   - `Flatten()`
   - `Dense(128, activation='relu')`
   - `Dense(10, activation='softmax')`
4. Compile and fit for 5 epochs; evaluate test accuracy.

**Notebooks that reinforce this section**

- `MLourse/Keras-CNN.ipynb` – 22 cells with a complete CNN workflow.
- `MLourse/Keras.ipynb` – introductory Dense network for context.

**Data files used**

- Fashion‑MNIST (built‑in) or the GAN notebook’s dataset.

---
## 🛠 Quick Exercise

Build the CNN model above, train for 3 epochs on Fashion‑MNIST, and report the test accuracy. Compare with a model that has only one Conv2D layer.

---
## 📋 Quick Quiz

**Q1:** Which layer is typically placed after a Conv2D layer to reduce spatial dimensions?  
A) Dense  
B) Flatten  
C) MaxPooling2D  
D) Dropout

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

**Q2:** The `activation='relu'` after a Conv2D layer:  
A) Increases computational cost dramatically  
B) Introduces non‑linearity, enabling the network to learn complex patterns  
C) Reduces overfitting directly  
D) Changes the input image size

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Conv2D learns filters that detect edges, textures, etc., at different positions.
- MaxPooling2D reduces overfitting and computational cost while keeping dominant features.
- Stack Conv → ReLU → Pool blocks hierarchically extract features from low‑level to high‑level.
- Transfer learning with ImageNet‑pretrained models can dramatically reduce training time.