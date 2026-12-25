---
title: "3️⃣2️⃣ Retrieval‑Augmented Generation"
description: "RAG pipelines with LangChain, vector stores, and practice on the course sample data."
slug: "32-rag"
sidebar_position: 33
---

# 3️⃣2️⃣ Retrieval‑Augmented Generation

**Theory (Slides 390‑415)**

- **RAG** combines a retriever (usually a dense passage retriever or BM25) with a generator (LLM) to ground responses in external knowledge.
- **Pipeline**: 
  1. **Ingest** – split documents into chunks, compute embeddings, store in a vector store (FAISS, Chroma, Pinecone).
  2. **Retrieve** – given a query, find the top‑k most similar chunks via cosine similarity.
  3. **Generate** – prepend the retrieved chunks to the LLM prompt; the LLM answers using the provided context.
- **Key components**: 
  - `langchain_core.documents.Document`
  - `langchain_openai.OpenAIEmbeddings` (ada‑002)
  - Vector stores: `Chroma`, `FAISS`, `Milvus`
  - Prompt template: `"\n\n".join([context, question])`
- **Evaluation**: answer correctness, faithfulness to retrieved context, and context recall.

**What to do next**

1. Load `MLCourse/GenAI/sample_data/data_lines.txt` (short text snippets used in the RAG notebooks).
2. Use `langchain_openai.OpenAIEmbeddings` to embed each line.
3. Create a `Chroma` vector store from the embeddings.
4. Write a retriever function: `db.similarity_search(query, k=3)`.
5. Build a prompt: `context = "\n".join([doc.page_content for doc in retrieved]); full_prompt = f"Answer the question based on the context:\\n\\n{context}\\n\\nQuestion: {query}"`.
6. Call an LLM (e.g., `gpt-3.5-turbo`) with the prompt and print the answer.

**Notebooks that reinforce this section**

- `MLCourse/GenAI/Data_RAG.ipynb` – 28 cells end‑to‑end RAG chain.
- `MLourse/GenAI/Data_RAG_Metrics.ipynb` – 38 cells with faithfulness/recall metrics.
- `MLourse/GenAI/Data_Advanced_RAG.ipynb` – 44 cells with retrieval‑augmented agents.

**Data files used**

- `MLCourse/GenAI/sample_data/data_lines.txt`

---
## 🛠 Quick Exercise

Load `data_lines.txt`, embed with OpenAIEmbeddings, add to Chroma, and retrieve the top 3 chunks for the query "What is the capital of France?".

---
## 📋 Quick Quiz

**Q1:** In a RAG pipeline, the retriever's main purpose is to:  
A) Generate the final answer  
B) Store all documents in a database  
C) Find the most relevant chunks for a given query  
D) Fine‑tune the LLM

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

**Q2:** The generator in RAG receives as input:  
A) Only the user's question  
B) The retrieved chunks concatenated with the question  
C) A random noise vector  
D) The LLM's hidden state only

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- RAG grounds LLM responses in external knowledge, reducing hallucinations.
- The pipeline has three stages: ingest (embed + store), retrieve (top‑k similar), generate (LLM with context).
- Vector stores like Chroma, FAISS, or Milvus make similarity search fast.
- Evaluation metrics include answer correctness, faithfulness, and context recall.