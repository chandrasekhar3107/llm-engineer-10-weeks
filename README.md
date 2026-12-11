# LLM Engineer: 10-Week Learning Log

A condensed 10-week version of a 24-week LLM engineering roadmap. Each week has a build deliverable, a daily plan, and a place to record what I learned, so this repo doubles as a revision notebook.

**Schedule:** Mon–Fri 2 hrs/day · Saturday 6 hrs · Sunday 4 hrs → about 20 hrs/week, 200 hrs total.

## Overview

| Week | Focus | Deliverable |
|------|-------|-------------|
| 1 | Python engineering | `async-llm-client` (typed, retries, tested) |
| 2 | Backend and deployment | FastAPI service in Docker |
| 3 | PyTorch and backprop | micrograd + tiny classifier |
| 4 | Transformer internals | Attention, decoder block, GPT from scratch |
| 5 | LLM generation and Hugging Face | Tokenization, sampling, inference benchmark |
| 6 | Retrieval | Embedding + hybrid search (FAISS, pgvector) |
| 7 | RAG evaluation | Cited Q&A + eval report (Ragas) |
| 8 | Tools, LangGraph, SQL agent | Restricted SQL agent with human approval |
| 9 | Fine-tuning and serving | LoRA model + vLLM benchmark |
| 10 | Capstone, portfolio, interviews | Polished flagship repo + mock interviews |

**What was trimmed from the 24-week original:** the full Karpathy video series, the deep system-design block, OpenTelemetry (only a light pass), and the 100–120 LeetCode target (reduced to steady daily practice). Revisit these after Week 10.

## Repo structure

```
llm-engineer-10-weeks/
├── README.md
├── week-01-python-async/
│   ├── NOTES.md          # concepts, learnings, doubts
│   ├── src/ tests/       # code
│   └── resources.md
├── week-02-fastapi-docker/
├── ...
└── week-10-capstone/
```

### Weekly NOTES.md template

```markdown
# Week N: <focus>
## Goal
## Concepts learned (in my own words)
## What I built
## Mistakes / things that confused me
## Interview questions I can now answer
## Revision cheat-sheet (5 bullets)
## Hours spent / Status
```

**Daily habit:** last 10 minutes of each session, write 3 bullets into `NOTES.md` and commit. Saturday ends with a merged weekly summary; Sunday ends with revision questions.

---

## Week 1: Python Engineering (Async LLM Client)

**Outcome:** a tested, typed, retry-safe async Python package.
**Resources:** [asyncio](https://docs.python.org/3/library/asyncio.html) · [typing](https://docs.python.org/3/library/typing.html) · [Pydantic](https://docs.pydantic.dev/latest/) · [HTTPX async](https://www.python-httpx.org/async/) · [pytest](https://docs.pytest.org/en/stable/) · [pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio) · [respx](https://github.com/lundberg/respx) · [Tenacity](https://github.com/jd/tenacity) · [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | Type hints, Pydantic | `LLMRequest` / `LLMResponse` models with validation |
| Tue | 2 | Generators, decorators, context managers | Timing decorator, chunk generator |
| Wed | 2 | asyncio + HTTPX | Concurrent API calls with a semaphore |
| Thu | 2 | Timeouts, retries, exceptions | Retry transient failures with backoff |
| Fri | 2 | pytest, mocking, config | 8+ mocked tests, env-based settings |
| Sat | 6 | Integration | Complete `src/llm_client` package |
| Sun | 4 | Review | README, push to GitHub, 5 coding problems |

**Done when:** timeouts + retries work, request validation works, no secrets in logs, 8+ tests pass.

---

## Week 2: FastAPI + Docker

**Outcome:** the Week 1 client exposed as an authenticated, containerized API.
**Resources:** [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) · [FastAPI repo](https://github.com/fastapi/fastapi) · [Docker get started](https://docs.docker.com/get-started/)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | FastAPI basics, routing, validation | `/health` and `/chat` endpoints using Pydantic models |
| Tue | 2 | Dependency injection, settings | Shared client via `Depends`, config from env |
| Wed | 2 | Auth and error handling | API-key auth, consistent error responses |
| Thu | 2 | Async endpoints, streaming | Streaming response endpoint |
| Fri | 2 | Docker basics | Dockerfile, run locally in a container |
| Sat | 6 | Integration | API tests with `TestClient`, docker-compose, multi-stage build |
| Sun | 4 | Review | README with run instructions, notes, 5 coding problems |

---

## Week 3: PyTorch Fundamentals

**Outcome:** understand backprop by hand, then train a small classifier.
**Resources:** [PyTorch tutorials](https://pytorch.org/tutorials/) · [Karpathy Zero to Hero](https://karpathy.ai/zero-to-hero.html)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | Tensors, autograd | Notebook of tensor ops and gradient checks |
| Tue | 2 | micrograd (part 1) | Value class with backward pass |
| Wed | 2 | micrograd (part 2) | Small MLP trained on toy data |
| Thu | 2 | `nn.Module`, loss, optimizers | Same MLP rewritten in PyTorch |
| Fri | 2 | Training loop, DataLoader | Train/val split, metrics logging |
| Sat | 6 | Classifier project | Train a small classifier, plot loss curves, write findings |
| Sun | 4 | Review | Notes on backprop, overfitting, learning rate; 5 coding problems |

---

## Week 4: Transformer Internals

**Outcome:** implement attention and a decoder block yourself.
**Resources:** [Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY) · [Annotated Transformer](https://github.com/harvardnlp/annotated-transformer) · [nanoGPT](https://github.com/karpathy/nanoGPT) · [LLMs from Scratch](https://github.com/rasbt/LLMs-from-scratch)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | Tokenization, embeddings, bigram baseline | Character-level bigram model |
| Tue | 2 | Self-attention | Single-head attention written from scratch |
| Wed | 2 | Multi-head attention, masking | Multi-head module with tests for shapes and causality |
| Thu | 2 | Transformer block (LayerNorm, MLP, residuals) | Full decoder block |
| Fri | 2 | Assemble GPT | Complete tiny GPT training on a small text file |
| Sat | 6 | Deep dive | Read `nanoGPT/model.py`, compare with your code, add RoPE if time permits |
| Sun | 4 | Review | Diagram attention flow in notes, explain it aloud, 5 coding problems |

---

## Week 5: LLM Generation and Hugging Face

**Outcome:** run real models and understand how text gets generated.
**Resources:** [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) · [Build a LLM from Scratch (Raschka)](https://www.manning.com/books/build-a-large-language-model-from-scratch)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | HF tokenizers | Compare tokenizers on the same text, note token counts |
| Tue | 2 | `transformers` pipelines and models | Run inference with a small open model |
| Wed | 2 | Sampling (temperature, top-k, top-p) | Implement sampling yourself on your tiny GPT |
| Thu | 2 | KV cache, context length | Notes plus a small experiment showing cache speedup |
| Fri | 2 | Pretraining vs fine-tuning vs inference | Concept sheet |
| Sat | 6 | Benchmark project | Benchmark latency and tokens/sec across 2 models and settings |
| Sun | 4 | Review | Write up results, 5 coding problems |

---

## Week 6: Retrieval

**Outcome:** a retrieval pipeline with measurable quality.
**Resources:** [Sentence Transformers](https://github.com/UKPLab/sentence-transformers) · [FAISS](https://github.com/facebookresearch/faiss) · [pgvector](https://github.com/pgvector/pgvector)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | Embeddings and similarity | Embed a document set, run cosine similarity |
| Tue | 2 | Chunking strategies | Compare 2–3 chunking approaches |
| Wed | 2 | FAISS | Baseline semantic search index |
| Thu | 2 | pgvector | Persist embeddings and metadata in PostgreSQL |
| Fri | 2 | Keyword search + hybrid | BM25 plus vector fusion |
| Sat | 6 | Retrieval evaluation | Build a labeled query set, compare recall@k across methods, add a reranker |
| Sun | 4 | Review | Notes on tradeoffs, 5 coding problems |

---

## Week 7: RAG and Evaluation

**Outcome:** cited question answering with an evaluation report.
**Resources:** [Ragas](https://github.com/explodinggradients/ragas) · [AI Engineering (Chip Huyen)](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | RAG pipeline design | End-to-end retrieve → prompt → answer |
| Tue | 2 | Prompting for grounded answers | Citations in answers, refuse when no context |
| Wed | 2 | Evaluation concepts | Read the AI Engineering evaluation chapter, summarize |
| Thu | 2 | Ragas | Faithfulness and relevance metrics on your pipeline |
| Fri | 2 | Failure analysis | Categorize 10+ failures (retrieval vs generation) |
| Sat | 6 | Improve and re-measure | Apply fixes, produce before/after eval report |
| Sun | 4 | Review | Publish report in repo, 5 coding problems |

---

## Week 8: Tools, LangGraph, and a SQL Agent

**Outcome:** a restricted analytics agent with human approval before SQL runs.
**Resources:** [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) · [LangGraph repo](https://github.com/langchain-ai/langgraph) · [HF Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) · [SQLGlot](https://github.com/tobymao/sqlglot) · [DuckDB Python](https://duckdb.org/docs/stable/clients/python/overview)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | Tool calling concepts | A simple tool-calling loop |
| Tue | 2 | LangGraph state and nodes | Small stateful graph with checkpointing |
| Wed | 2 | SQLGlot validation | SELECT-only policy enforcer with tests |
| Thu | 2 | DuckDB | Run SQL on synthetic analytics data |
| Fri | 2 | Human approval step | Interrupt for approval before execution |
| Sat | 6 | Assemble agent | Natural language → SQL → validate → approve → execute → answer |
| Sun | 4 | Review | Test tool selection and SQL accuracy on 15+ questions, 5 coding problems |

---

## Week 9: Fine-Tuning and Serving

**Outcome:** a LoRA fine-tuned model with held-out evaluation, plus a serving benchmark.
**Resources:** [PEFT](https://github.com/huggingface/peft) · [TRL](https://github.com/huggingface/trl) · [vLLM](https://github.com/vllm-project/vllm) · [vLLM docs](https://docs.vllm.ai/)

> **GPU note:** fine-tuning and vLLM need a GPU. Plan on Google Colab or Kaggle free tiers, or a rented cloud GPU for a few hours. Use a small model (under 1B parameters) to stay inside free limits.

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | LoRA concepts, dataset prep | Narrow task dataset with train/test split |
| Tue | 2 | PEFT setup | LoRA config, dry run |
| Wed | 2 | Training with TRL (SFT) | Fine-tune a small model |
| Thu | 2 | Evaluation | Compare base vs fine-tuned on held-out set |
| Fri | 2 | vLLM basics | Serve a model, continuous batching notes |
| Sat | 6 | Serving benchmark | Measure TTFT and throughput at different concurrency levels |
| Sun | 4 | Review | Write up results; light OpenTelemetry pass if time permits; 5 coding problems |

---

## Week 10: Capstone, Portfolio, and Interview Prep

**Outcome:** one polished flagship repo and interview readiness.
**Resources:** [Designing ML Systems](https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/) · [ML Interviews Book](https://github.com/chiphuyen/ml-interviews-book) · [Tech Interview Handbook](https://github.com/yangshun/tech-interview-handbook) · [Made With ML](https://github.com/GokuMohandas/Made-With-ML)

| Day | Hrs | Topic | Deliverable |
|-----|-----|-------|-------------|
| Mon | 2 | Choose capstone | Combine pieces (e.g. RAG + FastAPI + eval) into one project plan |
| Tue | 2 | Build | Core integration |
| Wed | 2 | Build | Tests, Docker, CI |
| Thu | 2 | System design practice | Design 2 LLM systems on paper, state tradeoffs |
| Fri | 2 | Mock interview | Explain attention, RAG, LoRA, evaluation aloud |
| Sat | 6 | Polish | README with architecture diagram, results, demo, clean commit history |
| Sun | 4 | Retrospective | Update this README with outcomes; plan next 4 weeks (the trimmed topics) |

---

## Progress tracker

| Week | Status | Hours | Repo link | Key takeaway |
|------|--------|-------|-----------|--------------|
| 1 | ⬜ | /20 | | |
| 2 | ⬜ | /20 | | |
| 3 | ⬜ | /20 | | |
| 4 | ⬜ | /20 | | |
| 5 | ⬜ | /20 | | |
| 6 | ⬜ | /20 | | |
| 7 | ⬜ | /20 | | |
| 8 | ⬜ | /20 | | |
| 9 | ⬜ | /20 | | |
| 10 | ⬜ | /20 | | |

## Rules for myself

1. Build something every week; reading alone doesn't count.
2. Commit daily, even small notes.
3. If a week slips, cut scope (optional resources first), not the deliverable's tests and README.
4. Revise: every Sunday, re-read the previous week's cheat-sheet.
