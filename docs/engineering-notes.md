# Enterprise Knowledge Assistant — engineering design

![Reference architecture](engineering-architecture.svg)

## Design and scope

The CLI ranks synthetic knowledge records using lexical overlap and IDF-weighted scoring.

## Security boundaries

It yields citation IDs and extracts or abstains; the optional external draft is separated from evidence.

No vectors, tenant isolation, real knowledge base, or live model-quality benchmark is provided.

## Verification and failure behavior

Unit tests exercise citation grounding, abstention and mocked external I/O.

Review the README and CI results for reproducible commands. Do not present a passing static or mock test as evidence of production deployment or live control effectiveness.

## Production evolution

Add permission filtering, chunking, embeddings, retrieval evaluation, latency/cost observability and authorized enterprise integration.
