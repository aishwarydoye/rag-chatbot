# Improvement Note

## History-Aware Follow-Up Question Rewriting (Implemented in `rag_improved.py`)

### Issue It Solves
In the baseline pipeline ([rag.py](../rag.py) / [results_before.md](results_before.md)), every question was searched in isolation without any memory of earlier chat messages. When a user asked a follow-up question containing pronouns like `"it"` or `"its"`, vector search could not tell what topic the user meant:
* **Q4 (`What happens if it is too high?` — right after Q3 `What does the learning rate control?`):** Retrieved `03_llm_and_rag.pdf` (score `0.63`) and gave the **wrong answer** about *temperature* (*"If the temperature is set too high, the model’s output becomes more random and less predictable."*) instead of *learning rate*.
* **Q2 (`What are its two main types?` — right after Q1 `What is supervised learning?`):** Pulled chunks from 3 different files (`02_deep_learning.pdf` `0.66`, `01_machine_learning_basics.pdf` `0.66`, `04_model_evaluation.pdf` `0.65`) and only answered correctly by luck because Chunk 2 happened to mention classification and regression.

### What Was Changed (What It Improves)
* Added `rewrite_question(question, history)` using `REWRITE_PROMPT` in [rag_improved.py](../rag_improved.py).
* Before searching Chroma, it passes the last 3 `(question, answer)` turns to Groq (`openai/gpt-oss-20b`, `temperature=0`) to rewrite follow-up questions into clear, standalone search queries.
* This improves **retrieval relevance and answer accuracy on multi-turn follow-up questions** while keeping out-of-scope refusals (`Q10`–`Q12`) intact.

### Before vs. After Comparison (`results_before.md` vs. `results_after.md`)
| Question | Before (`results_before.md`) | After (`results_after.md`) |
|---|---|---|
| **Q2.** *What are its two main types?* | No rewrite; `01_machine_learning_basics.pdf` ranked #2 (`0.66`) behind `02_deep_learning.pdf` (`0.66`). | Rewritten to `"What are the two main types of supervised learning?"`; `01_machine_learning_basics.pdf` ranked **#1 (`0.72`)** and answered accurately. |
| **Q4.** *What happens if it is too high?* | **Wrong topic:** retrieved `03_llm_and_rag.pdf` (`0.63`) and answered about *temperature*. | Rewritten to `"What happens if the learning rate is too high?"`; retrieved `02_deep_learning.pdf` (**#1, `0.71`**) and answered: *"If the learning rate is too high, training can become unstable."* (`Sources: 02_deep_learning.pdf page 1`). |
| **Q1, Q3, Q5–Q9** (In-doc / Two sections) | Answered accurately. | All answered accurately. |
| **Q10–Q12** (Out-of-scope) | Returned `The available information is insufficient to answer this question.` | Still returned `The available information is insufficient to answer this question.` (no hallucination). |

---

## Suggested Future Improvements (Not Yet Implemented)

### 1. Stream Answers Word-by-Word (`st.write_stream`)
* **What problem it solves:** In [app.py](../app.py), `rag.answer()` uses `chain.invoke(...)`, so the user waits at a `"Thinking..."` spinner until Groq finishes generating the entire paragraph (~2.5–3 s) before any text appears.
* **How it works:** Change `chain.invoke(...)` to `chain.stream(...)` and render streamed tokens in [app.py](../app.py) using Streamlit's `st.write_stream(...)`.
* **What it improves:** Drops **time-to-first-word** to ~0.3–0.5 s—words appear live in the chat bubble while the rest of the answer is still generating.

### 2. Smart Follow-Up Detection in `rag_improved.py` (Speed + API Quota)
* **What problem it solves:** In [rag_improved.py](../rag_improved.py), once `history` has at least 1 message, `rewrite_question()` makes an extra Groq call on every single question—even clear standalone ones like `"What is XGBoost?"` or `"What is hallucination in an LLM?"`. That doubles latency and consumes twice as much of Groq's 100 requests/day free quota.
* **How it works:** Only call `rewrite_question()` when the question looks like a follow-up (for example, contains reference words such as `it`, `its`, `they`, `that`, `this`, `those`, `above`, or is under 5 words).
* **What it improves:** Cuts LLM calls and response time roughly in **half** on standalone questions (and prevents accidental over-rewriting like Q3 becoming `"...in supervised learning?"`), while keeping follow-ups like **Q2** and **Q4** fixed.

