---
title: "7️⃣ Probability Density Functions"
description: "Continuous distributions – PDF, CDF, and practice with scipy and notebook exercises."
slug: "07-probability-density"
sidebar_position: 7
---

# 7️⃣ Probability Density Functions

**Theory (Slides 24‑25)**

- A **Probability Density Function (PDF)** describes the likelihood of a continuous random variable taking a given value.
- The total area under a PDF curve = 1.
- Common distributions: Normal (Gaussian), Uniform, Exponential.
- Relationship between PDF and CDF (Cumulative Distribution Function).

**What to do next**

1. Import `scipy.stats` as `st`.
2. Create a standard normal PDF: `x = np.linspace(-3,3,100); y = st.norm.pdf(x)`.
3. Plot with Matplotlib Seaborn: `sns.lineplot(x=x, y=y)`.
4. Shade the area between -1 and 1 to illustrate the 68‑95‑99.7 rule.

**Notebooks that reinforce this section**

- `MLCourse/Distributions.ipynb` – 18 cells exploring discrete and continuous distributions.
- `MLCourse/Moments.ipynb` – links PDF shape to skew/kurtosis.

**Data files used**

- None required for the core concept, but later you’ll apply it to `mammographic_masses.data.txt`.

---
## 🛠 Quick Exercise

Using `scipy.stats.norm`, compute the probability that a standard normal variable is less than 1.96 (i.e., `cdf(1.96)`). What value do you get?

*Expected: ≈0.975*  

---
## 📋 Quick Quiz

**Q1:** The total area under a PDF curve is always:  
A) 0  
B) 1  
C) infinity  
D) depends on the distribution

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Which of the following **is** a continuous distribution?  
A) Binomial  
B) Poisson  
C) Normal  
D) Hypergeometric

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

---
## 🔑 Key Takeaways

- A PDF can take values greater than 1; only the integral over the whole space must be 1.
- The CDF at a point gives the probability that the variable is ≤ that point.
- The 68‑95‑99.7 rule: ~68% within ±1σ, ~95% within ±2σ, ~99.7% within ±3σ for a normal distribution.