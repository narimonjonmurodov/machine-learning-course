---
title: "2️⃣8️⃣ Transfer Learning"
description: "Pretrained models, fine‑tuning, and practice on mammogram classification."
slug: "28-transfer-learning"
sidebar_position: 29
---

# 2️⃣8️⃣ Transfer Learning

**Theory (Slides 325‑332)**

- **Transfer learning** – take a model trained on a large dataset (e.g., ImageNet) and reuse it for a new task.
- **Fine‑tuning** – unfreeze some top layers and continue training on the new data.
- **Feature extraction** – freeze all layers and use the model’s penultimate activations as features.
- **Common architectures**: ResNet, VGG, EfficientNet, XGBoost (as a “model” in ensemble contexts).
- **Why it works**: early layers learn generic features (edges, textures); later layers are task‑specific.

**What to do next**

1. Load `MLCourse/mammo_masses_project.ipynb` (or use `tf.keras.applications.MobileNetV2` with ImageNet weights).
2. Replace the top classification head with a new `Dense(2, activation='softmax')` for benign vs. malignant.
3. Freeze the base model initially; train the new head for 2‑3 epochs.
4. Unfreeze the top 20% of base layers and fine‑train for another 3‑5 epochs with a lower learning rate (e.g., 1e‑4).
5. Compare training/validation accuracy before and after unfreezing.

**Notebooks that reinforce this section**

- `MLourse/TransferLearning.ipynb` – 21 cells guiding a MobileNetV2 fine‑tune on the mammogram project.
- `MLourse/VariationalAutoEncoders.ipynb` – latent‑space concepts that overlap with transfer learning.

**Data files used**

- `MLCourse/mammographic_masses.data.txt`
- Keras ImageNet pretrained weights (downloaded automatically).

---
## 🛠 Quick Exercise

Use MobileNetV2 with ImageNet weights, freeze the base, add a `GlobalAveragePooling2D` + `Dense(2, softmax)` head. Train for 3 epochs on the mammogram dataset. Then unfreeze the top 10 layers and fine‑train for 2 more epochs with lr=1e‑4. Compare results.

---
## 📋 Quick Quiz

**Q1:** In transfer learning, "feature extraction" means:  
A) Retrain the entire model from scratch  
B) Freeze all base layers and only train the new head  
C) Replace the optimizer  
D) Increase the learning rate

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Fine‑tuning typically unfreezes:  
A) The entire base model  
B) The last few layers of the base model  
C) Only the input preprocessing  
D) The loss function

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Transfer learning leverages pre‑trained models (ImageNet) to jump‑start training on a new task.
- Fine‑tuning unfreezes progressively more base layers with lower learning rates.
- Feature extraction (frozen base) is fastest; fine‑tuning usually yields better accuracy.
- Common backbones: ResNet, VGG, EfficientNet, XGBoost (for tabular data).