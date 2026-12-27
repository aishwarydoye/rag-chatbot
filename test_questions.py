"""Runs 8 test questions and saves the answers. Usage: python test_questions.py before"""
import sys
import time

import rag

QUESTIONS = [
    ("In documents", "What is supervised learning?"),
    ("In documents", "What does the learning rate control?"),
    ("In documents", "What is hallucination in an LLM?"),
    ("In documents", "What is the difference between precision and recall?"),
    ("Two sections", "What is overfitting and how can it be reduced?"),
    ("Two sections", "How do embeddings and chunking help a RAG system?"),
    ("Not in documents", "What is the price of gold today?"),
    ("Not in documents", "How does a random forest work?"),
]

label = sys.argv[1] if len(sys.argv) > 1 else "before"
store = rag.build_store(rag.load_folder())
lines = [f"# Test results: {label}", ""]

for number, (kind, question) in enumerate(QUESTIONS, start=1):
    reply, results = rag.answer(store, question)
    found = ", ".join(f"{r['source']} p{r['page']} ({r['score']:.2f})" for r in results)
    lines += [f"## Q{number}. {question}", f"Type: {kind}", "", reply, "", f"Retrieved: {found}", ""]
    print(f"Done {number}/{len(QUESTIONS)}")
    time.sleep(5)  # stay within free tier rate limits

with open(f"results_{label}.md", "w", encoding="utf-8") as file:
    file.write("\n".join(lines))
print(f"Saved results_{label}.md")
