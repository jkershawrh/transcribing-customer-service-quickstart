# Architecture

```mermaid
flowchart LR
  Client-->Proxy
  Proxy-->Policy
  Policy-->Backend["${inference_endpoint}"]
  Proxy-->Ledger
```

