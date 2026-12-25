---
title: "2️⃣7️⃣ Keras – RNNs"
description: "Recurrent Neural Networks with Keras – theory, sequences, and practice."
slug: "27-keras-rnn"
sidebar_position: 27
---

# 2️⃣7️⃣ Keras – RNNs

**Theory (Slides 314‑317)**

- **RNN** processes sequences step‑by‑step, maintaining a hidden state \(h_t\) that carries information from previous steps.
- **Vanishing/exploding gradients** – why simple RNNs struggle with long sequences.
- **LSTM** (Long Short‑Term Memory) – gated cell that regulates information flow via input, forget, and output gates.
- **GRU** (Gated Recurrent Unit) – simpler LSTM with two gates (reset + update).
- **Bidirectional** RNN – processes sequence forward and backward; doubles hidden size.

**What to do next**

1. Load a text or time‑series dataset (or use the IMDB reviews built‑in dataset: `tf.keras.datasets.imdb`).
2. Tokenise and pad sequences to a fixed length (`preprocessing.sequence.pad_sequences`).
3. Build a `Sequential` model with an `Embedding` layer, an `LSTM` (or `GRU`) layer, and a `Dense` output with `sigmoid`.
4. Compile with `binary_crossentropy`, `adam`, and `accuracy`.
5. Train for 3‑4 epochs on the training split; monitor validation accuracy.

**Notebooks that reinforce this section**

- `MLourse/Keras-RNN.ipynb` – 21 cells guiding an LSTM text‑classification exercise.
- `MLourse/Keras.ipynb` – basic Dense network for context.

**Data files used**

- IMDB reviews (built‑in) or any sequence dataset you provide.

---
## 🛠 Quick Exercise

Load IMDB, tokenise sequences, pad to length 100, build an LSTM model, and train for 2 epochs. Report training and validation accuracy.

---
## 📋 Quick Quiz

**Q1:** Vanishing gradients in simple RNNs occur because:  
A) The hidden state is too small  
B) Repeated multiplication of gradients through time steps can shrink them exponentially  
C) The output layer is too wide  
D) The data is not normalized

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** An LSTM gating mechanism solves the vanishing gradient problem by:  
A) Removing the hidden state entirely  
B) Controlling information flow with input/forget/output gates  
C) Using a linear activation only  
D) Increasing the learning rate

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- Simple RNNs struggle with sequences longer than ~10 time steps due to vanishing/exploding gradients.
- LSTM and GRU gated architectures maintain a constant error flow through constant error carriages (CECs).
- Bidirectional RNNs capture both past and future context; useful for sequence tagging.
- Padding sequences to a fixed length is required before feeding them to RNN/E layers.