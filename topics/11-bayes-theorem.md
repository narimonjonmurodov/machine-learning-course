---
title: "1️⃣1️⃣ Bayes’ Theorem"
description: "Naïve Bayes classifier – theory, spam‑filter example, and notebook practice."
slug: "11-bayes-theorem"
sidebar_position: 11
---

# 1️⃣1️⃣ Bayes’ Theorem

**Theory (Slides 51‑52)**

- Bayes’ Theorem revisited: \( P(A|B) = \frac{P(B|A)\,P(A)}{P(B)} \).
- **Naïve Bayes** assumption: features are conditionally independent given the class.
- For a binary classification task with features \(x_1,\dots,x_n\):
  \[ P(\text{class}|x_1,\dots,x_n) \propto P(\text{class}) \prod_{i=1}^n P(x_i|\text{class}) \]
- **Bernoulli Naïve Bayes** for binary features (e.g., word present/absent in spam filtering).
- **Multinomial Naïve Bayes** for count features (term frequencies).

**What to do next**

1. Load the spam/ham email corpus (`MLCourse/emails/ham/` and `MLCourse/emails/spam/`).
2. Convert each email to a binary vector of word counts (use `sklearn.feature_extraction.text.CountVectorizer` with `binary=True`).
3. Train a `MultinomialNB` classifier and evaluate accuracy via 5‑fold cross‑validation.
4. Compare with a BernoulliNB variant.

**Notebooks that reinforce this section**

- `MLourse/NaiveBayes.ipynb` – 12 cells building a spam filter with Naïve Bayes.
- `MLourse/ConditionalProbabilityExercise.ipynb` + `Solution.ipynb` – prerequisite practice.

**Data files used**

- `MLCourse/emails/ham/` (2 500 files)
- `MLourse/emails/spam/` (500 files)

---
## 🛠 Quick Exercise

Create a small dataset: 2 spam emails containing the word "free", 2 ham emails without "free". Use `CountVectorizer(binary=True)` and train `MultinomialNB`. What’s the training accuracy?

*Expected: near 100 % on the tiny training set.*  

---
## 📋 Quick Quiz

**Q1:** In Naïve Bayes, the "naïve" assumption is that features are:  
A) Independent given the class  
B) Independent of the class  
C) Correlated with each other  
D) Normally distributed

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** Which Naïve Bayes variant would you use for text classification with word count features?  
A) BernoulliNB  
B) MultinomialNB  
C) GaussianNB  
D) ComplementNB

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Despite the "naïve" assumption, Naïve Bayes often works well for high‑dimensional text data.
- BernoulliNB is for binary features (word present/absent); MultinomialNB is for count features.
- Log‑probability summation prevents underflow when computing products of many tiny probabilities.