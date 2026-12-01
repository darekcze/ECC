---
name: dc4i-ecc-database
description: "Review database changes for correctness, bounded migration, backward compatibility, and rollback."
license: MIT
metadata:
  origin: DC4I ECC adaptation
  version: 0.1.0
---

# dc4i-ecc-database

Use existing canonical database and migration conventions; first inspect schema and constraints read-only. Determine compatibility, data volume, lock impact, indexes, query plans, tenancy and access boundaries. Never expose real records or credentials in reports.
Write and test migration plus rollback or documented forward recovery against a representative nonproduction fixture. Validate integrity and idempotence; use bounded transactions and project-approved commands. No production DDL/DML, privilege grants or data export without the existing authorization path.
Record exact migration revision, test evidence, expected operational impact, rollout gate, recovery and unresolved risks.

## Provenance
Adapted from ECC v2.2.3 (MIT, Affaan Mustafa). Upstream reference paths: skills/postgres-patterns/SKILL.md, skills/database-migrations/SKILL.md. Follow the host's actual permissions and canonical project instructions.
