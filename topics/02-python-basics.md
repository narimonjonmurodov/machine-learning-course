---
title: "2️⃣ Python Basics"
description: "Core Python syntax, control flow, functions, and an intro to NumPy."
slug: "02-python-basics"
sidebar_position: 2
---

# 2️⃣ Python Basics

**Theory (Slides 3‑5)**

- Variables, data types, and operators.
- Control flow: `if`, `elif`, `else` and loops (`for`, `while`).
- Functions: definition, arguments, return values, and default parameters.
- Introduction to **NumPy**: arrays, basic operations, and vectorized computation.

**What to do next**

1. Open a new Jupyter notebook (`jupyter notebook`).
2. Practice writing a function that computes the factorial of a number both recursively and iteratively.
3. Import NumPy and create a 1‑D array of 10 random numbers, then compute its mean and standard deviation using NumPy functions (not Python loops).

**Notebooks that reinforce this section**

- `MLCourse/Python101.ipynb` – cells 13‑42 cover Python fundamentals and NumPy basics.

**Data files used later**

- The skills you practice here will be applied to `house-votes-84.data.txt`, `mammographic_masses.data.txt`, and the MovieLens datasets.

---
## 🛠 Quick Exercise

Write a function `is_prime(n)` that returns `True` if `n` is a prime number and `False` otherwise. Test it on `n = 17` and `n = 20`.

*Expected output: `17 → True`, `20 → False`*  

---
## 📋 Quick Quiz

**Q1:** Which of the following creates a NumPy array from a Python list `lst`?  
A) `np.lst(lst)`  
B) `np.array(lst)`  
C) `np.list(lst)`  
D) `np.make_array(lst)`

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** What does `np.mean([1, 2, 3])` return?  
A) `2`  
B) `1`  
C) `6`  
D) `Error`

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

---
## 🔑 Key Takeaways

- Functions reduce code duplication; always document inputs/outputs with a docstring.
- NumPy vectorises operations – avoid Python loops over arrays when possible.
- `np.mean`, `np.std`, and `np.median` are the most common descriptive statistics.