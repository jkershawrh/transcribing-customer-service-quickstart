# Run it governed: policy-aware proxy for AI workloads

Transcribing customer service calls into text on cpu, running extract, classification, extraction — OpenAI-compatible proxy with observable headers and env-t...

## Table of Contents

- [Overview](#overview)
- [Detailed Description](#detailed-description)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Deploy](#deploy)
- [Repository Structure](#repository-structure)
- [References](#references)
- [Technical Details](#technical-details)
- [Tags](#tags)
- [What This Does Not Claim](#what-this-does-not-claim)
- [Evidence](#evidence)
- [License](#license)
- [Attribution](#attribution)
- [Maintenance](#maintenance)

## Overview

Teams running AI workloads lack visibility into transcribing customer service calls into text on cpu, running extract, classification, extraction. Without measurement, costs drift, routing is blind, and compliance is manual. This quickstart provides an observable proxy that makes the workload measurable.

## Detailed Description

This quickstart deploys an OpenAI-compatible proxy in front of `${inference_endpoint}`. Every request is observed (headers `X-Router-Label`, `X-Meter-Cost`, `X-Gate-Verdict` where applicable), and the operator configures endpoints via environment variables — no hard-coded hosts. Consumers send normal chat completions; operators manage budgets, routes, and evidence collection. Prompt: "Transcribing customer service calls into text on cpu, running extract, classification, extraction".

### See It in Action

```sh
curl -s http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"my-model","messages":[{"role":"user","content":"hello"}]}' | jq .
```

### Architecture

```mermaid
flowchart LR
  Client-->Proxy
  Proxy-->Policy
  Policy-->Backend["${inference_endpoint}"]
  Proxy-->Ledger
```


See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full diagram.

## Requirements

### Hardware

- x86_64 or compatible; no accelerator required for proxy logic.

### Software

- Kubernetes / OpenShift cluster
- Helm 3.x
- Python 3.11+ for tests

### Permissions

- Ability to create Deployments, Services, ConfigMaps, Secrets in a namespace.

## Deploy

### Prerequisites

- `helm` and `kubectl` configured for your cluster.
- Set `inference_endpoint` to your model endpoint (templated `\${inference_endpoint}`).

### Installation

```sh
helm install transcribing-customer-service ./chart --set inference_endpoint="\${inference_endpoint}"
```

### Validating

```sh
helm lint ./chart
helm template transcribing-customer-service ./chart --set inference_endpoint="https://example.com/v1" | head -20
make test-all
```

### Delete

```sh
helm uninstall transcribing-customer-service
```

## Repository Structure

```
transcribing-customer-service/
  chart/         Helm chart (Chart.yaml, values.yaml, templates/)
  docs/          ARCHITECTURE.md + attribution
  contracts/     OpenAPI spec
  tests/         validation_matrix.yaml + unit/publication gates
  src/           proxy source (stub)
  LICENSE        Apache-2.0
```

## References

- OpenAI Chat Completions API
- Helm documentation

## Technical Details

| Env var | Meaning |
|---|---|
| `inference_endpoint` | Upstream model endpoint (OpenAI-compatible) |
| `pricing_config` | Per-model pricing config (if cost-aware) |
| `retrieval_endpoint` | Vector store endpoint (if RAG) |

Backend URLs and credentials are NEVER in this repository: each is supplied
at deploy time from a Secret or environment, and the publication test
enforces it.

## Tags

`general` `proxy` `openai-compatible` `helm`

## What This Does Not Claim

This quickstart does not claim production-grade latency, accuracy, or cost
savings without measurement. Benchmarks in `tests/benchmark_rubric.yaml` are
empty until recorded against a real backend. Overhead, accuracy, and savings
are unmeasured until evidence is collected.

## Evidence

- [validation matrix](tests/validation_matrix.yaml)
- [claim registry](tests/claim_registry.yaml)
- [benchmark rubric](tests/benchmark_rubric.yaml)
- [evidence](docs/evidence/) — dated, measured, negative results included

## License

Licensed under the [Apache License 2.0](LICENSE).

## Attribution

See [docs/ATTRIBUTION.md](docs/ATTRIBUTION.md).

## Maintenance

Maintained by the quickstart-factory. File issues against the factory repo.
