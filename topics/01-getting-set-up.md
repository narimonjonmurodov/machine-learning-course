---
title: "1️⃣ Getting Set Up"
description: "Installation checklist – Anaconda or hosted environment – and download course materials."
slug: "01-getting-set-up"
sidebar_position: 1
---

# 1️⃣ Getting Set Up

**Theory (Slides 1‑3)**

- Hosted environment (requires subscription) **or** install Anaconda.
- If using Anaconda: open an Anaconda command prompt / terminal and run:
  - `conda install pydotplus`
  - `pip install tensorflow`
- Download course materials from <https://www.sundog-education.com/machine-learning>.

**What to do next**

1. Open an Anaconda Prompt (Windows) or terminal (macOS/Linux).
2. Run the two install commands above.
3. Clone or download this repo to your machine.
4. Verify the setup by launching Jupyter: `jupyter notebook` and opening any notebook.

**Notebooks that reinforce this section**

- `MLCourse/Python101.ipynb` – first 12 cells (intro + setup).
- `MLCourse/DeepLearningProject.ipynb` – quick sanity‑check cell.

**Data files used later in the course**

- `MLCourse/house-votes-84.data.txt`
- `MLCourse/mammographic_masses.data.txt`
- `MLCourse/ml-100k/` (MovieLens‑100k)
- `MLCourse/MNIST_data/` (image files)

> **Tip:** If you’re using the hosted version, all kernels are pre‑installed – just start a new notebook and you’re ready to go.

---
## 🛠 Quick Exercise

Open a new notebook and run:

```python
import subprocess
result = subprocess.run(['conda', '--version'], capture_output=True, text=True)
print("Conda version:", result.stdout.strip())
```

*What do you see? (Expected: a version string like `conda 23.7.0`)*  

---
## 📋 Quick Quiz

**Q1:** Which of the following is **not** a valid way to install TensorFlow?  
A) `pip install tensorflow`  
B) `conda install tensorflow`  
C) `apt-get install tensorflow`  
D) `pip3 install tensorflow-gpu`

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong> — `apt-get` is for system packages; TensorFlow is installed via pip/conda.</details>

---
## 🔑 Key Takeaways

- Choose **hosted** (easier, subscription) or **Anaconda** (local, fully customizable).
- Always run `conda install pydotplus` before importing `pydotplus` in notebooks.
- Download the course materials **before** starting the first notebook.