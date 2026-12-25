---
title: "1️⃣0️⃣ Conditional Probability"
description: "P(A|B) notation, Bayes' rule, and exercise notebook with solutions."
slug: "10-conditional-probability"
sidebar_position: 10
---

# 1️⃣0️⃣ Conditional Probability

**Theory (Slides 47‑51)**

- **Conditional probability** – P(A|B) = P(A∧B) / P(B), the probability of A given that B has occurred.
- **Multiplication rule** – P(A∧B) = P(A|B) · P(B).
- **Bayes' Theorem** – P(A|B) = P(B|A) · P(A) / P(B).
- Law of total probability used to compute P(B).

**What to do next**

1. Suppose P(Spam) = 0.2, P(Contains‑"free" | Spam) = 0.8, P(Contains‑"free" | ¬Spam) = 0.1. Use Bayes' rule to compute P(Spam | Contains‑"free").
2. Open `MLCourse/ConditionalProbabilityExercise.ipynb` and complete the exercise cells (they guide you through a email‑spam example).
3. Check your answer against `MLCourse/ConditionalProbabilitySolution.ipynb`.

**Notebooks that reinforce this section**

- `MLCourse/ConditionalProbabilityExercise.ipynb` + `Solution.ipynb` – 22 + 9 cells.
- `MLourse/NaiveBayes.ipynb` – builds on conditional probability for classification.

**Data files used**

- The email spam corpus (`MLourse/emails/ham/` and `MLourse/emails/spam/`) is the real‑world data behind the exercise.

---
## 🛠 Quick Exercise

Given: P(A) = 0.6, P(B) = 0.5, P(A∧B) = 0.3. Compute:
1. P(A|B)
2. P(B|A)
3. P(¬A|B)

*Answers: 1) 0.6, 2) 0.5, 3) 0.4*  

---
## 📋 Quick Quiz

**Q1:** P(A|B) is read as: "the probability of A given that B has:"  
A) Occurred  
B) Not occurred  
C) Been measured  
D) Been weighted

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** Bayes' Theorem allows you to reverse conditional probabilities: compute P(A|B) from P(B|A), P(A), and:  
A) P(B|¬B)  
B) P(B)  
C) P(A∧B)  
D) P(¬A)

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Conditional probability is the foundation of Naïve Bayes, diagnostic testing, and many A/B measurement tools.
- Always verify P(B) > 0 before computing P(A|B).
- Bayes' Theorem updates beliefs with new evidence.