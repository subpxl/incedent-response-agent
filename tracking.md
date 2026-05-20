# TRACKING.md

# Incident Response Platform

Goal:

logs → hybrid retrieval → RCA reasoning → structured incident report

---

# Phase 1 — Foundation

## Setup

* [*] Create monorepo structure
* [*] Setup FastAPI backend
* [*] Setup Next.js frontend
* [*] Setup Docker + docker-compose
* [*] Setup shared config/types/utils
* [ ] Setup logging + env management
* [ ] Setup pytest + CI

## Done When

* local stack runs successfully
* frontend connects to backend

---

# Phase 2 — Log Ingestion

## Build ingestion-service

* [ ] Parse raw logs
* [ ] Normalize timestamps
* [ ] Extract metadata

  * service
  * severity
  * environment
  * trace_id
* [ ] Store normalized logs
* [ ] Add batch ingestion API
* [ ] Add file ingestion

## Output Format

```json
{
  "timestamp": "...",
  "service": "checkout-service",
  "severity": "error",
  "message": "postgres pool exhausted"
}
```

## Done When

* logs become structured events

---

# Phase 3 — Embeddings + Vector DB

## Semantic Search

* [ ] Add sentence-transformers
* [ ] Generate embeddings
* [ ] Setup Qdrant
* [ ] Store vectors + metadata
* [ ] Add vector search API
* [ ] Add persistence

## Done When

* semantic log retrieval works

---

# Phase 4 — BM25 Keyword Search

## Exact Retrieval

* [ ] Setup OpenSearch
* [ ] Index normalized logs
* [ ] Add BM25 search
* [ ] Add metadata filtering

  * service
  * severity
  * time range

## Done When

* exact keyword retrieval works

---

# Phase 5 — Hybrid Retrieval

## Combine Retrieval Methods

* [ ] Create retrieval-service
* [ ] Merge vector + BM25 results
* [ ] Add score fusion
* [ ] Add top-k retrieval
* [ ] Add reranking

## Done When

query → relevant logs consistently

---

# Phase 6 — Context Builder

## Incident Context

* [ ] Sort logs chronologically
* [ ] Remove duplicates
* [ ] Group related events
* [ ] Build timelines
* [ ] Expand trace-related logs
* [ ] Create LLM-ready context

## Done When

* retrieved logs form coherent incidents

---

# Phase 7 — Reasoning Service

## RCA Engine

* [ ] Integrate Ollama
* [ ] Create RCA prompts
* [ ] Detect root cause
* [ ] Detect affected systems
* [ ] Generate timeline
* [ ] Add confidence score
* [ ] Add remediation suggestions
* [ ] Return structured JSON

## Example Output

```json
{
  "root_cause": "postgres pool exhaustion",
  "affected_services": [
    "checkout-service",
    "payment-service"
  ],
  "confidence": 0.84
}
```

## Done When

* logs → reliable incident analysis

---

# Phase 8 — API Layer

## Backend APIs

* [ ] Add ingestion endpoint
* [ ] Add search endpoint
* [ ] Add RCA endpoint
* [ ] Add health checks
* [ ] Add auth middleware
* [ ] Add OpenAPI docs

## Done When

* platform usable externally

---

# Phase 9 — Dashboard

## Frontend

* [ ] Incident viewer
* [ ] Timeline viewer
* [ ] Search UI
* [ ] RCA panel
* [ ] Evidence panel
* [ ] Confidence visualization
* [ ] Live updates

## Done When

* incidents analyzable visually

---

# Phase 10 — Streaming Logs

## Real-Time Pipeline

* [ ] Setup Kafka
* [ ] Add streaming ingestion
* [ ] Add async embedding workers
* [ ] Add retry queues
* [ ] Add live indexing

## Done When

* real-time ingestion works

---

# Phase 11 — Evaluation

## Quality Metrics

* [ ] Retrieval precision tests
* [ ] Hallucination checks
* [ ] RCA accuracy evaluation
* [ ] Latency benchmarks
* [ ] Regression tests

## Done When

* platform quality measurable

---

# Phase 12 — Observability

## Monitor the Platform

* [ ] Add Prometheus metrics
* [ ] Add Grafana dashboards
* [ ] Add OpenTelemetry tracing
* [ ] Add structured logs
* [ ] Add token usage tracking

## Done When

* platform is observable

---

# Phase 13 — Incident Memory

## Historical Knowledge

* [ ] Store incidents
* [ ] Store postmortems
* [ ] Add similarity search
* [ ] Add runbook retrieval
* [ ] Add historical RCA lookup

## Done When

* platform learns from past incidents

---

# Later Improvements

* [ ] topology graphs
* [ ] deployment correlation
* [ ] anomaly detection
* [ ] causal graphs
* [ ] automated remediation
* [ ] Kubernetes integration
* [ ] synthetic incident generation
* [ ] distributed tracing correlation

---
