# Enterprise RAG Knowledge Assistant

![Enterprise Knowledge Assistant — reference architecture](docs/engineering-architecture.svg)

[Engineering design notes](docs/engineering-notes.md) · [Repository files](https://github.com/yeshpal-devops/enterprise-rag-knowledge-assistant)

**Portfolio reference lab · standalone repository · sandbox only**

Lexical retrieval using IDF-weighted overlap, citation IDs and abstention. A synthetic corpus of operational policies supplies extracts; no vector database, genuine corporate documents or professional model-performance claims. Run the CLI from this repository root.

```bash
python -m rag.assistant "failed release rollback procedure"
python -m rag.assistant "unknown question about cooking"
```

Optional generation:
```bash
python -m rag.assistant "failed release rollback procedure" --external-draft
```

Set OPENAI_API_KEY and OPENAI_MODEL securely in your environment and use synthetic questions only. The query and chosen excerpts are sent to OpenAI Responses API; this can create charges. Store=false is requested but does not guarantee zero provider retention. The draft is separate, unverified, and never used to make an automatic decision. The deterministic result remains available if the model fails. Tests check retrieval, abstention, citation integrity, and mocked model I/O. Next: chunking, embeddings, tenant-access filtering, labeled evaluation set, quality/latency metrics and deployment with authorized data.

## Engineering scope

**Problem addressed:** Evidence-grounded knowledge retrieval.

**Technical flow:** Synthetic question → lexical ranked search → citations / abstention → optional draft.

**Verification target:** Verify evidence citations, abstention and mocked model adapter.

## Repository layout

- `docs/engineering-architecture.svg` — architecture visual.
- `docs/engineering-notes.md` — design, boundaries and verification.
- `rag/__init__.py`
- `rag/assistant.py`
- `rag/corpus.json`
- `shared/__init__.py`
- `shared/draft.py`
- `tests/test_lab.py`
- `.github/workflows/verify.yml` — validation-only CI, no cloud credentials or deployment.
- `SECURITY.md` — safe use and reporting guidance.

## Reproduce the checks

From the repository root:

```bash
python -m unittest discover -s tests -v
```

The CI workflow is intended to run the same validation on pushes and pull requests. A configured workflow is not evidence of a successful run. See the Actions tab for actual results. These files are portfolio lab material, not a claim of customer delivery, certification, or production experience.
