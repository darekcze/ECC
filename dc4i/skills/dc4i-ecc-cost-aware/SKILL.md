---
name: dc4i-ecc-cost-aware
description: "Choose deterministic processing or the cheapest qualified existing route, honoring central quota and budget controls."
license: MIT
metadata:
  origin: DC4I ECC adaptation
  version: 0.1.0
---

# dc4i-ecc-cost-aware

Classify a task by deterministic feasibility, uncertainty, complexity and consequence. Use validated parsing, rules, SQL or a deterministic classifier before LLM inference when sufficient.
For LLM work ask the existing quota governor and router for an admissible route. Do not hardcode providers, models, keys or prices. Reuse scoped context and cached results where appropriate; bound retries and escalate only if necessary. Do not bypass exhausted quotas or invoke unauthorized paid fallback.
Measure actual provider/model when available, input/cache/output tokens, wall time, retries and cost; record UNKNOWN instead of guessing. Compare quality at the same acceptance criteria. Never optimize cost by weakening security or acceptance.

## Provenance
Adapted from ECC v2.2.3 (MIT, Affaan Mustafa). Upstream reference paths: skills/cost-aware-llm-pipeline/SKILL.md, skills/regex-vs-llm-structured-text/SKILL.md. Follow the host's actual permissions and canonical project instructions.
