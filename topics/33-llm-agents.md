---
title: "3️⃣3️⃣ LLM Agents &amp; Multi‑Agent Patterns"
description: "Auto‑GPT‑style workflows, tool use, and coordination patterns."
slug: "33-llm-agents"
sidebar_position: 34
---

# 3️⃣3️⃣ LLM Agents &amp; Multi‑Agent Patterns

**Theory (Slides 416‑421)**

- **LLM Agent** – an LLM that, in a loop, (1) observes the current state, (2) decides on an action (e.g., "use a calculator", "search the web", "call a function"), and (3) updates the state. The loop terminates when a "stop" action is selected.
- **ReAct pattern** – Thought‑Action‑Observation cycle; combines reasoning (Thought) with concrete actions (Action) and observation feedback.
- **Tool‑use** – predefined functions the LLM can call (e.g., `search`, `calc`, `db_query`). The model outputs a JSON‑style `tool_call` that your executor runs.
- **Multi‑agent coordination** – several specialized agents (planner, executor, critic) communicating via a shared memory or message bus.
- **Common patterns**: ReAct, CoT (Chain‑of‑Thought), Toolformer, AutoGPT.

**What to do next**

1. Import `langgraph` or use the `langchain` `AgentExecutor` with a set of tools (e.g., a calculator, a search tool).
2. Define a simple tool: `def get_current_time(): return datetime.now().isoformat()`.
3. Create an agent with `initialize_agent([tool], llm, agent="react", verbose=True)`.
4. Run the agent with prompts like "What is the weather in Paris?" (if you add a weather tool) or "Calculate 12 × √ 49 and tell me the result".
5. Observe the Thought‑Action‑Observation trace in the logs.

**Notebooks that reinforce this section**

- `MLCourse/GenAI/Data_Agent.ipynb` – 36 cells building a data‑retrieval agent.
- `MLourse/GenAI/Data_Agent_SDK.ipynb` – 16 cells on the Agents SDK + Vector Stores.
- `MLourse/GenAI/ResponsesFunctions.py` – function‑calling demo.

**Data files used**

- No fixed dataset; you’ll synthesise prompts and tool definitions.

---
## 🛠 Quick Exercise

Set up a ReAct agent with a calculator tool and run it on: "What is (15 + 27) × 3?". Observe the Thought‑Action‑Observation trace.

---
## 📋 Quick Quiz

**Q1:** In the ReAct pattern, the loop consists of:  
A) Think‑Act‑Observe  
B) Plan‑Execute‑Review  
C) Input‑Process‑Output  
D) Train‑Validate‑Deploy

<details><summary>Click to reveal the answer</summary><strong>Answer: A</strong></details>

**Q2:** Tool‑use in LLM agents typically outputs:  
A) Plain text description  
B) JSON‑style `tool_call` with name and arguments  
C) A Python function definition  
D) A SQL query string

<details><summary>Click to reveal the answer</summary><strong>Answer: B</strong></details>

---
## 🔑 Key Takeaways

- The ReAct pattern makes agent behaviour interpretable – you can read the "Thought" at each step.
- Tool‑use allows the LLM to call external functions (calculator, search, DB queries).
- Multi‑agent setups split responsibilities (planner, executor, critic) for complex tasks.
- Common patterns include ReAct, Chain‑of‑Thought, and AutoGPT‑style autonomous loops.