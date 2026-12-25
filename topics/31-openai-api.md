---
title: "3️⃣1️⃣ The OpenAI API"
description: "Chat completions, embeddings, audio transcription, and function calling practice."
slug: "31-openai-api"
sidebar_position: 32
---

# 3️⃣1️⃣ The OpenAI API

**Theory (Slides 377‑390)**

- **Chat Completions** – `gpt‑3.5‑turbo` or `gpt‑4` with a system + user message list.
- **Embeddings** – `text-embedding-ada-002` produces a 1536‑dim vector; cosine similarity measures semantic proximity.
- **Audio Transcription/Translation** – Whisper model for mp3/wav files (used in the course’s `GenAI/Audio.py`).
- **Function Calling** – describe JSON schemas; the model returns a function name + arguments for downstream execution.
- **Moderation** – check user input against OpenAI’s policy before sending to the model.

**What to do next**

1. Set your OpenAI API key as an environment variable: `export OPENAI_API_KEY="sk-…"`.
2. Replicate the `GenAI/Chat-Completions.py` pattern: prompt → `client.chat.completions.create` → print the assistant message.
3. Test embeddings: create two sentences, compute their vectors, and print the cosine similarity (`np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))`).
4. Transcribe one of the `MLCourse/GenAI/*.mp3` files using `client.audio.transcriptions.create(model="whisper-1", file=...)`.
5. (Optional) Define a simple function schema (e.g., `get_weather(city)`) and call the model with `function_call={"name":"get_weather","arguments":'{"city":"San Francisco"}'}`.

**Notebooks that reinforce this section**

- `MLCourse/GenAI/Chat-Completions.py` – script demo.
- `MLourse/GenAI/Embedding.py` – embedding generation and similarity.
- `MLourse/GenAI/Audio.py` – Whisper transcription.
- `MLourse/GenAI/Responses.py` – assistant responses (beta).

**Data files used**

- `MLourse/GenAI/*.mp3` (hi.mp3, french.mp3)
- No external CSVs needed for the API demos.

---
## 🛠 Quick Exercise

Set `OPENAI_API_KEY` and run:
```python
import openai, os
openai.api_key = os.getenv("OPENAI_API_KEY")
resp = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=[{"role":"user","content":"Say hello!"}])
print(resp.choices[0].message.content)
```

*Expected: "Hello! How can I help you today?"*  

---
## 📋 Quick Quiz

**Q1:** Which endpoint provides chat completion with `gpt‑3.5‑turbo`?  
A) `openai.Completion.create`  
B) `openai.ChatCompletion.create`  
C) `openai.Embedding.create`  
D) `openai.Audio.create`

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

**Q2:** Whisper can transcribe:  
A) Only .wav files  
B) Only .mp3 files  
C) Both .wav and .mp3 (and other audio formats)  
D) Only text files

<details><summary>Click to reveal the answer</summary><strong>Answer: C</strong></details>

---
## 🔑 Key Takeaways

- Always keep your API key secure – use environment variables, never hard‑code.
- Chat completions use a message list `[{"role": "system", ...}, {"role": "user", "content": "..."}]`.
- Embeddings are 1536‑dim vectors; cosine similarity measures semantic proximity.
- Whisper supports multilingual transcription and translation.
- Function calling lets the model output JSON‑structured calls for downstream execution.