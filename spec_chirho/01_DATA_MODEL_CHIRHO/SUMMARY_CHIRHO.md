# For God so loved the world that He gave His only begotten Son...
# 01_DATA_MODEL_CHIRHO/ — Summary

> AI-maintained. Last updated: 2024-12-01

## Purpose
Contains YAML schema definitions that are the **source of truth** for all data types.

## Contents
| File | Description |
|------|-------------|
| _enums_chirho.yaml | Shared enumerations |
| _relations_chirho.yaml | Cross-table relationships |
| [table]_chirho.yaml | Individual table definitions |

## Generated Outputs
From these YAML files, the following are auto-generated:
- `*.HUMAN_CHIRHO.md` — Human-readable documentation
- `src/lib/server/db/schema_chirho/` — Drizzle schema
- `src/lib/types_chirho/` — TypeScript types
