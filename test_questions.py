"""Runs test questions (including follow-ups) and saves answers with retrieved chunks."""
import sys
import time
from pathlib import Path

import rag
import rag_improved

QUESTIONS = [
    ("In documents", "What is supervised learning?"),
    ("Follow-up", "What are its two main types?"),
    ("In documents", "What does the learning rate control?"),
    ("Follow-up", "What happens if it is too high?"),
    ("In documents", "What is hallucination in an LLM?"),
    ("In documents", "What is the difference between precision and recall?"),
    ("Two sections", "What is overfitting and how can it be reduced?"),
    ("Two sections", "How do embeddings and chunking help a RAG system?"),
    ("In documents", "What is the vanishing gradient problem and what reduces it?"),
    ("Not in documents", "What is the price of gold today?"),
    ("Not in documents", "How does a random forest work?"),
    ("Not in documents", "What is XGBoost?"),
]

label = sys.argv[1] if len(sys.argv) > 1 else "before"
engine = rag_improved if label == "after" else rag
store = engine.build_store(engine.load_folder())
lines = [f"# Test results: {label}", ""]
history = []

for number, (kind, question) in enumerate(QUESTIONS, start=1):
    if label == "after":
        search_query = engine.rewrite_question(question, history)
        reply, results = engine.answer(store, question, history, search_query=search_query)
        history.append((question, reply))
    else:
        search_query = None
        reply, results = engine.answer(store, question)

    lines += [f"## Q{number}. {question}", f"Type: {kind}"]
    if search_query and search_query != question:
        lines.append(f"Rewritten query: `{search_query}`")
    lines += ["", reply, "", "### Retrieved chunks", ""]
    for idx, r in enumerate(results, start=1):
        chunk_text = r["text"].replace("\n", " ").strip()
        lines += [
            f"{idx}. **{r['source']}** (page {r['page']}, score {r['score']:.2f})",
            f"   > {chunk_text}",
            "",
        ]
    print(f"Done {number}/{len(QUESTIONS)}")
    time.sleep(5)  # stay within free tier rate limits

output_path = Path(__file__).parent / "docs" / f"results_{label}.md"
output_path.parent.mkdir(exist_ok=True)
output_path.write_text("\n".join(lines), encoding="utf-8")
print(f"Saved {output_path}")
