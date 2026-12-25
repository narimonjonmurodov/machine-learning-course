---
title: "2️⃣2️⃣ Spark Introduction"
description: "RDDs, MLlib basics, and small‑scale Spark practice with MovieLens data."
slug: "22-spark-intro"
sidebar_position: 22
---

# 2️⃣2️⃣ Spark Introduction

**Theory (Slides 216‑241)**

- **Resilient Distributed Datasets (RDDs)** – the fundamental data structure of Spark: immutable, partitioned collections of objects.
- **Transformations** (`map`, `filter`, `flatMap`) and **actions** (`collect`, `reduce`, `count`).
- **DataFrame API** – higher‑level structure, optimiser‑aware, works with SQL.
- **MLlib common algorithms**: linear regression, K‑means, PCA, logistic regression, naive Bayes.
- **Pipeline** – chain of stages (feature transformation → model → evaluation).

**What to do next** (local mode, no cluster needed)

1. Ensure PySpark is installed: `pip install pyspark`.
2. Start a local Spark session: `spark = SparkSession.builder.appName('ml‑course').getOrCreate()`.
3. Load `MLCourse/ml-100k/u.data` as a DataFrame with schema `userId INT, movieId INT, rating FLOAT, timestamp LONG`.
4. Perform a `groupBy('userId').agg(avg('rating').alias('avg_rating'))` and show the top 10 users by average rating.
5. Train a `LinearRegression` via MLlib on a small synthetic dataset to see the syntax.

**Notebooks that reinforce this section**

- `MLCourse/SparkLinearRegression.py` – standalone script.
- `MLCourse/SparkKMeans.py` – K‑means in Spark.
- `MLourse/SparkDecisionTree.py` – decision tree trainer.
- `MLourse/SparkPCA.py` – PCA demonstration.

**Data files used**

- `MLCourse/ml-100k/` (small enough for local Spark)
- `MLourse/ml-100k/u.data`

> **Tip:** When running PySpark locally, use `master('local[*]')` to utilise all CPU cores.
---
## 🛠 Quick Exercise

Start PySpark in local mode and load `ml-100k/u.data` as a DataFrame. Compute the average rating per user and show the top 5 users.

---
## 📋 Quick Quiz

**Q1:** The fundamental data structure in Spark is:  
A) DataFrame  
B) RDD  
C) Dataset  
D) Table

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Transformations in Spark are:  
A) Actions that return a value  
B) Lazy‑evaluated operations that create a new dataset  
C) Immediate computations  
D) SQL queries only

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- RDDs are the low‑level API; DataFrames provide optimisation and SQL interop.
- Transformations (`map`, `filter`) build a lineage; actions (`collect`, `trigger` computation).
- MLlib implements common ML algorithms distributed across a cluster (or locally).
- Pipelines chain feature transformers, models, and evaluators.