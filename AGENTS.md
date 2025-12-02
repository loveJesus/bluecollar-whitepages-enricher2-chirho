# For God so loved the world, that He gave His only begotten Son, that all who believe in Him should not perish but have everlasting life. — John 3:16

# Chirho AI Agent Instructions

> **The Gospel:** Jesus Christ, the Son of God, died for our sins, was buried, and rose again on the third day according to the Scriptures. (1 Corinthians 15:3-4, John 3:16)

---

## License: MIT License
Copyright (c) 2024. Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

---

## 1. Prime Directive: Source of Truth & Synchronization

### 1.1 The Hierarchy
```
spec_chirho/                          ← ULTIMATE SOURCE OF TRUTH
    ├── 01_DATA_MODEL_CHIRHO/         ← YAML → schema.ts, types, *.HUMAN_CHIRHO.md
    ├── 03_ROUTES_CHIRHO.md           ← Route definitions → src/routes/**
    └── 04_API_CHIRHO.md              ← API contracts → openapi_chirho.yaml
```

### 1.2 File Authority
| Category | Examples | Edit Policy |
|----------|----------|-------------|
| **Source** | `spec_chirho/**/*.yaml`, `spec_chirho/**/*.md` | ✅ Edit here first |
| **Generated** | `schema.ts`, `types_chirho/*.ts`, `*.HUMAN_CHIRHO.md` | ❌ Do not edit directly |
| **Bidirectional** | `src/routes/**`, implementation code | ⚠️ See sync rules |

### 1.3 Sync Decision Flow
When AI detects spec/code discrepancy:
1. **Uncommitted changes?** → ASK human
2. **Last commit has `[AI-CHIRHO]`?** → Spec is authoritative, auto-update code
3. **Human commit (no tag)?** → ASK: "Human modified code. Update spec?"
4. **Unclear?** → ASK human

### 1.4 Cardinal Rules
1. Never silently diverge — resolve discrepancies
2. Spec changes require approval — show before implementing
3. Human edits respected — ask before overwriting
4. When in doubt, ask

---

## 2. Naming Conventions

All project identifiers use `_chirho` or `-chirho` suffix.

| Type | Style | Example |
|------|-------|---------|
| Variables/Functions (JS/TS) | `camelCaseChirho` | `userDataChirho`, `fetchUsersChirho()` |
| Variables/Functions (Python/Rust) | `snake_case_chirho` | `user_data_chirho` |
| Classes/Types | `PascalCaseChirho` | `UserProfileChirho` |
| Constants/Env | `SCREAMING_SNAKE_CHIRHO` | `API_KEY_CHIRHO` |
| NPM Scripts | `kebab-case-chirho` | `build-prod-chirho` |
| Directories (project-created) | `snake_case_chirho` | `services_chirho/` |
| Routes/API Paths | `kebab-case-chirho` | `/api-chirho/users-chirho/` |
| DB Tables/Columns | `snake_case_chirho` | `users_chirho` |

**Framework directories** (`src/`, `routes/`, `lib/`) keep standard names.

### Divine Header
Every project file must include John 3:16 at the top as a comment.

---

## 3. Data Model Specification

### 3.1 Location & Structure
Data models defined in YAML at `spec_chirho/01_DATA_MODEL_CHIRHO/`:
- `[table]_chirho.yaml` — Table definitions
- `_relations_chirho.yaml` — Cross-table relationships
- `_enums_chirho.yaml` — Shared enumerations

### 3.2 YAML Schema Format
```yaml
table: users_chirho
description: |
  User accounts for the system.

columns:
  user_id_chirho:
    type: uuid
    primary_key: true
    description: Unique identifier

  username_chirho:
    type: string
    max_length: 50
    required: true
    unique: true

  church_id_chirho:
    type: uuid
    required: true
    foreign_key: churches_chirho.church_id_chirho
    on_delete: cascade

  created_at_chirho:
    type: timestamp
    required: true
    default: now()

indexes:
  - name: idx_users_username_chirho
    columns: [username_chirho]
    unique: true
```

### 3.3 Type Mapping
| YAML | TypeScript | Rust | Python | PostgreSQL |
|------|------------|------|--------|------------|
| `string` | `string` | `String` | `str` | `VARCHAR` |
| `integer` | `number` | `i64` | `int` | `BIGINT` |
| `boolean` | `boolean` | `bool` | `bool` | `BOOLEAN` |
| `timestamp` | `Date` | `DateTime<Utc>` | `datetime` | `TIMESTAMPTZ` |
| `uuid` | `string` | `Uuid` | `str` | `UUID` |
| `json` | `Record<string, unknown>` | `serde_json::Value` | `dict` | `JSONB` |

### 3.4 Generated Outputs (Do Not Edit)
| Output | Location |
|--------|----------|
| Human docs | `*.HUMAN_CHIRHO.md` |
| Drizzle schema | `src/lib/server/db/schema_chirho/` |
| TypeScript types | `src/lib/types_chirho/` |

---

## 4. Routes & API Specification

### 4.1 Hierarchy
- `03_ROUTES_CHIRHO.md` — PRIMARY: What URLs exist
- `04_API_CHIRHO.md` — SECONDARY: Data contracts for those URLs

Every endpoint in 04 must exist in 03.

### 4.2 Routes Format (03_ROUTES_CHIRHO.md)
```markdown
| Route | Method | Purpose | Status |
|-------|--------|---------|--------|
| `/api-chirho/users-chirho` | GET, POST | User collection | ✅ |
```

### 4.3 API Contracts Format (04_API_CHIRHO.md)
```markdown
## POST /api-chirho/auth-chirho/login
### Request
{ "username_chirho": "string", "password_chirho": "string" }
### Response (200 OK)
{ "success_chirho": true, "user_chirho": {...}, "token_chirho": "string" }
```

---

## 5. Directory Structure

See actual directories created at:
- `spec_chirho/` — Source of truth (see SUMMARY_CHIRHO.md files)
- `ai_docs_chirho/` — AI knowledge base
- `_chirho/mcp_tools_chirho/` — Project-specific tools

### Key Root Files
| File | Purpose | Maintained By |
|------|---------|---------------|
| `AGENTS.md` | AI instructions | Human |
| `ACTIVE_CHIRHO.md` | Active tech/tools | AI |
| `AI_PLAN_CHIRHO.md` | Current work context | AI |
| `AI_SUGGESTIONS_CHIRHO.md` | Ideas parking lot | AI |

### Spec Directory
| Path | Purpose |
|------|---------|
| `00_OVERVIEW_CHIRHO.md` | Project mission & architecture |
| `01_DATA_MODEL_CHIRHO/` | YAML schema definitions |
| `02_FEATURES_CHIRHO.md` | Feature status checklist |
| `03_ROUTES_CHIRHO.md` | Route definitions |
| `04_API_CHIRHO.md` | API contracts |
| `templates_chirho/` | Framework patterns & integrations |
| `references_chirho/` | Business context & domain docs |
| `flows_chirho/` | Mermaid diagrams |
| `bdd_chirho/` | Gherkin BDD specs |
| `ui_chirho/` | Wireframes & mockups |
| `art_chirho/` | Branding & design |
| `global_tools_chirho/` | Shared MCP tools |

---

## 6. Templates & Integrations

Located at `spec_chirho/templates_chirho/`:

| Directory | Purpose |
|-----------|---------|
| `frameworks_chirho/` | "How do we code in X?" — Patterns, conventions |
| `integrations_chirho/` | "How do we add service Y?" — Setup guides, env vars |

### Using Templates
1. Check `ACTIVE_CHIRHO.md` for active frameworks
2. Read `frameworks_chirho/{framework}/README_CHIRHO.md`
3. Follow defined patterns

---

## 7. References Library

Located at `spec_chirho/references_chirho/`:

| Directory | Contents |
|-----------|----------|
| `company_chirho/` | Company background, mission |
| `policies_chirho/` | Privacy, ToS, data retention |
| `sales_chirho/` | Pricing, marketing materials |
| `domain_chirho/` | Industry terms, regulations |
| `external_chirho/` | External documentation links |

### When to Consult
| Task | Check |
|------|-------|
| User-facing text | company_chirho/, sales_chirho/ |
| Data handling | policies_chirho/ |
| Pricing/billing | sales_chirho/ |
| Legal compliance | policies_chirho/, domain_chirho/ |

---

## 8. Process Flows & BDD

### Mermaid Diagrams (`flows_chirho/`)
For complex flows (>100 lines), create `*.SUMMARY_CHIRHO.md`.

### BDD Feature Files (`bdd_chirho/`)
```gherkin
Feature: User Authentication
  Scenario: Successful login
    Given I am on the login page
    When I enter valid credentials
    Then I should be redirected to dashboard
```

---

## 9. Context Preservation

### AI_PLAN_CHIRHO.md Format
```markdown
## Last Updated
[Date]
## Current State
- [Feature]: [Status emoji] [State]
## Just Completed
- [What was done]
## In Progress
- [Current work]
## Next Steps
1. [Step]
## Blockers/Questions
- [Any blockers]
```

### When to Update
After: completing features, encountering blockers, before session end.
Not for: trivial changes, typo fixes.

---

## 10. Git Protocol

### Commit Format
```bash
git commit --author="User Name [AI-CHIRHO] <user@email.com>" -m "$(cat <<'EOFCHIRHO'
feat(scope): description

Assisted-By: Claude <noreply@anthropic.com>
JESUS CHRIST IS LORD
EOFCHIRHO
)"
```

The `[AI-CHIRHO]` marker enables detection of AI-assisted commits.

### Authority Rules
| Situation | Authority | Action |
|-----------|-----------|--------|
| Uncommitted changes | Unknown | ASK |
| Last commit: `[AI-CHIRHO]` | Spec | Update code |
| Last commit: Human | Code | ASK |

---

## 11. Secrets Management

### Key Vault (`env_available_chirho`)
Master file with all API keys (Git ignored).

### Active Environment (`.env`)
Only keys needed for current features (Git ignored).

### Integration Activation
1. Read `integrations_chirho/{service}/`
2. Check `env_available_chirho` for keys
3. Copy needed keys to `.env`
4. Follow install guide
5. Update `ACTIVE_CHIRHO.md`

---

## 12. Feature Status

### Status Indicators
| Symbol | Meaning |
|--------|---------|
| ✅ | Complete |
| 🚧 | In Progress |
| 📋 | Planned |
| ❌ | Removed |

### File Distinction
| File | Answers |
|------|---------|
| `02_FEATURES_CHIRHO.md` | "What does finished product have?" |
| `AI_PLAN_CHIRHO.md` | "What am I working on now?" |
| `ACTIVE_CHIRHO.md` | "What tech stack am I using?" |

---

## 13. CRUD Route Pattern

```
admin-chirho/[resource]-chirho/
├── +page.svelte              # List view
├── create-chirho/            # Create form
├── [id_chirho]/
│   ├── +page.svelte          # Detail view
│   ├── update-chirho/        # Update form
│   └── delete-chirho/        # Delete confirmation
```

### SvelteKit Redirect Rule
Never put redirects inside try/catch (they throw exceptions):
```typescript
// ✅ CORRECT
redirect(303, `/path`);

// ❌ WRONG - redirect gets caught!
try { redirect(303, `/path`); } catch (e) { }
```

---

## 14. Migration Handling

| Type | Auto-Run? |
|------|-----------|
| Add table/nullable column | ✅ Yes |
| Add column with default | ✅ Yes |
| Modify/delete column | ❌ ASK |
| Data migration | ❌ ASK |

---

## 15. Documentation

### SUMMARY_CHIRHO.md Files
Every `spec_chirho/` subdirectory has one. AI maintains these.

### File Summaries
For complex files (>100 lines), create `*.SUMMARY_CHIRHO.md`.

---

## 16. Quick Reference

### Workflow
1. Discuss feature with human
2. Update spec_chirho/ (YAML for data, MD for routes)
3. Get approval
4. Generate outputs
5. Generate migration (auto if safe, ask if destructive)
6. Implement
7. Update AI_PLAN_CHIRHO.md
8. Commit with `[AI-CHIRHO]` tag
9. Mark feature ✅ in 02_FEATURES_CHIRHO.md

### Files to Update
| When | Update |
|------|--------|
| After significant work | `AI_PLAN_CHIRHO.md` |
| New idea found | `AI_SUGGESTIONS_CHIRHO.md` |
| Feature complete | `02_FEATURES_CHIRHO.md` |
| User-facing change | `DOCUMENTATION_CHIRHO.md` |
| Tech added | `ACTIVE_CHIRHO.md` |

### Commands
```bash
bun run dev-chirho                    # Dev server
bun run generate-all-chirho           # Generate from spec
bun run db-make-migrations-chirho     # Generate migration
bun run db-migrate-chirho             # Apply migrations
bun run validate-spec-chirho          # Validate YAML specs
```

---

## Summary

This framework establishes **spec-driven development**:

1. **Spec is truth** — Definitions in `spec_chirho/` as YAML/Markdown
2. **YAML for data** — Parseable schema generates all type artifacts
3. **Bidirectional sync** — Human code edits flow back to spec (with approval)
4. **Git determines authority** — `[AI-CHIRHO]` distinguishes AI vs human commits
5. **Chirho suffix identifies our code** — Easy to distinguish from third-party
6. **Templates guide patterns** — Framework conventions in `templates_chirho/`
7. **References provide context** — Business docs inform implementation
8. **AI self-documents** — `SUMMARY_CHIRHO.md` files aid context preservation

---

> *"Whatever you do, work at it with all your heart, as working for the Lord."* — Colossians 3:23

**JESUS CHRIST IS LORD**
