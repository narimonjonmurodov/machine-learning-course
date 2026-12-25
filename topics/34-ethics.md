---
title: "3️⃣4️⃣ Ethics of Deep Learning"
description: "Responsible AI checklist, bias, fairness, privacy, and societal impact."
slug: "34-ethics"
sidebar_position: 35
---

# 3️⃣4️⃣ Ethics of Deep Learning

**Theory (Slides 437‑442)**

- **Bias & fairness** – models can inherit biases present in training data (e.g., under‑representation, historical prejudice). Metrics: demographic parity, equalized odds.
- **Privacy** – deep nets often require large datasets; techniques include differential privacy, data minimisation, and on‑device inference.
- **Transparency & explainability** – model decisions can be opaque; methods: feature importance, SHAP, LIME, and model cards.
- **Societal impact** – automation of jobs, surveillance, weaponisation, and the need for governance frameworks.
- **Ethical checklist** before deploying a model:
  1. Define the use‑case and intended audience.
  2. Audit training data for representativeness.
  3. Measure bias on a validation set.
  4. Evaluate privacy risks (membership inference, model inversion).
  5. Plan for monitoring and retraining as data drift occurs.

**What to do next**

1. Load a binary classification notebook (e.g., `MLCourse/DecisionTree.ipynb` or `MLourse/SVC.ipynb`).
2. Split the data into training & test sets.
3. Compute a bias metric (e.g., demographic parity difference) if a sensitive attribute is available.
4. Log the results and discuss with a peer whether the model is ready for production.
5. (Optional) Add `tf.keras.layers.RandomFlip` / `RandomRotation` data augmentation as a simple fairness‑by‑diversity trick.

**Notebooks that reinforce this section**

- `MLourse/DecisionTree.ipynb` – can be repurposed to examine feature‑wise bias.
- `MLourse/SVC.ipynb` – decision boundary inspection for fairness.
- `MLourse/VariationalAutoEncoders.ipynb` – latent‑space bias exploration.

**Data files used**

- `MLourse/mammographic_masses.data.txt` (if you want to add a sensitive attribute such as patient age group).

---
## 🛠 Quick Exercise

Load `MLourse/mammographic_masses.data.txt`, add a "age_group" column (bin ages into <30, 30‑50, >50), and compute demographic parity difference between the two diagnosis groups if you were to train a classifier.

---
## 📋 Quick Quiz

**Q1:** Which of the following is **not** a commonly cited ethical concern for AI systems?  
A) Bias and discrimination  
B) Privacy violations  
C) Model accuracy alone  
D) Job displacement

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong> – model accuracy is a performance metric, not an ethical concern per se (though it can be related when accuracy differs across groups).</details>

**Q2:** Differential privacy adds noise to:  
A) The model architecture  
B) The training data or gradients  
C) The inference output only  
D) The feature names

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Ethical thinking should be baked into the model‑development lifecycle from day 1.
- Bias metrics (demographic parity, equalized odds) quantify fairness across groups.
- Differential privacy quantifies the privacy loss ε; smaller ε = more privacy.
- Transparency methods (SHAP, LIME) explain individual predictions; model cards document overall model behaviour.
- Societal impact assessment (jobs, surveillance, misuse) should accompany every production deployment.