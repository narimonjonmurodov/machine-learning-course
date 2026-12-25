---
title: "2️⃣1️⃣ TF‑IDF & Information Retrieval"
description: "Term‑frequency × inverse‑document‑frequency, document similarity, and practice on a small TSV."
slug: "21-tf-idf"
sidebar_position: 21
---

# 2️⃣1️⃣ TF‑IDF & Information Retrieval

**Theory (Slides 241‑248)**

- **Term Frequency (TF)** – how often a term appears in a document: \( tf_{t,d} = \frac{c_{t,d}}{\sum_{t'} c_{t',d}} \).
- **Inverse Document Frequency (IDF)** – penalises terms that appear in many documents: \( idf_t = \log\frac{N}{1 + df_t} \), where N = total documents, \(df_t\) = document frequency.
- **TF‑IDF** – element‑wise product: \( tfidf_{t,d} = tf_{t,d} \times idf_t \).
- **Cosine similarity** between two document vectors measures how similar they are irrespective of magnitude.

**What to do next**

1. Load `MLCourse/subset-small.tsv` (treat each row as a "document" of text tokens).
2. Use `sklearn.feature_extraction.text.TfidfVectorizer` to compute the TF‑IDF matrix.
3. Compute the cosine similarity matrix (`sklearn.metrics.pairwise.cosine_similarity`).
4. Print the top‑5 most similar document pairs.
5. (Optional) Inspect the vocabulary and IDF weights to understand which terms are discriminative.

**Notebooks that reinforce this section**

- `MLourse/TopPages.ipynb` – 23 cells with TF‑IDF exercises.
- `MLourse/TF-IDF.py` – standalone script demo.

**Data files used**

- `MLCourse/subset-small.tsv`

---
## 🛠 Quick Exercise

Run `TfidfVectorizer` on `subset-small.tsv` and output the shape of the TF‑IDF matrix. Then compute cosine similarity between the first and last document and report the value.

---
## 📋 Quick Quiz

**Q1:** TF‑IDF weighting serves to:  
A) Increase the frequency of common words  
B) Decrease the weight of terms that appear in many documents  
C) Normalise all documents to unit length  
D) Convert text to binary values

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Cosine similarity between two vectors ranges from:  
A) 0 to 1  
B) –1 to 1  
C) –∞ to ∞  
D) 0 to ∞

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong> – –1 means opposite direction, 1 means identical direction, 0 means orthogonal.

---
## 🔑 Key Takeaways

- TF‑IDF transforms a text corpus into a numeric matrix ready for ML models.
- Cosine similarity is preferred over Euclidean distance for text because it ignores document length.
- IDF penalises "stop‑words" like "the", "a", "an" that appear in almost every document.