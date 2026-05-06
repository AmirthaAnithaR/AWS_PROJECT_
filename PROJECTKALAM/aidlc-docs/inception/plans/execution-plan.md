# Execution Plan
# Resume + Portfolio Builder

---

## Detailed Analysis Summary

### Change Impact Assessment

| Impact Area | Applies | Description |
|---|---|---|
| User-facing changes | Yes | New web application — entire UI is user-facing |
| Structural changes | Yes | Greenfield — full project structure being created |
| Data model changes | Yes | New SQLite schema with profile table |
| API changes | Yes | New Flask routes: GET /, POST /save, GET /view |
| NFR impact | Low | Local-only app, single user, no scaling concerns |

### Risk Assessment

| Factor | Rating |
|---|---|
| **Risk Level** | Low |
| **Rollback Complexity** | Easy (greenfield — nothing to break) |
| **Testing Complexity** | Simple (single-user, local, no integrations) |

---

## Workflow Visualization

```
INCEPTION PHASE
  [x] Workspace Detection    — COMPLETED
  [x] Requirements Analysis  — COMPLETED
  [ ] User Stories           — SKIP
  [ ] Workflow Planning      — IN PROGRESS (this stage)
  [ ] Application Design     — EXECUTE
  [ ] Units Generation       — SKIP

CONSTRUCTION PHASE (Single Unit)
  [ ] Functional Design      — EXECUTE
  [ ] NFR Requirements       — SKIP
  [ ] NFR Design             — SKIP
  [ ] Infrastructure Design  — SKIP
  [ ] Code Generation        — EXECUTE (always)
  [ ] Build and Test         — EXECUTE (always)

OPERATIONS PHASE
  [ ] Operations             — PLACEHOLDER
```

---

## Phases to Execute

### INCEPTION PHASE

- [x] Workspace Detection — COMPLETED
  - Greenfield project confirmed, no existing code
- [x] Requirements Analysis — COMPLETED
  - Full requirements captured with GitHub/LinkedIn addition
- [ ] User Stories — **SKIP**
  - Rationale: Single-user CRUD app with one clear persona (fresh graduate). No complex user journeys, no multi-persona acceptance criteria needed. Skipping keeps the workflow lean.
- [x] Workflow Planning — IN PROGRESS
- [ ] Application Design — **EXECUTE**
  - Rationale: Greenfield project with multiple new components (Flask app, DB layer, 2 templates, CSS/JS). Defining component responsibilities and interfaces upfront prevents rework during code generation.
- [ ] Units Generation — **SKIP**
  - Rationale: The entire application is a single cohesive unit. All components (backend, frontend, DB) are tightly coupled and developed together. No parallel work streams needed.

### CONSTRUCTION PHASE (Single Unit)

- [ ] Functional Design — **EXECUTE**
  - Rationale: New SQLite data model, save-vs-update business logic, form pre-population logic, and conditional display of optional fields (GitHub/LinkedIn) all benefit from explicit design before coding.
- [ ] NFR Requirements — **SKIP**
  - Rationale: Tech stack fully determined in requirements (Flask, SQLite, HTML/CSS/JS, browser print-to-PDF). No open NFR decisions remain.
- [ ] NFR Design — **SKIP**
  - Rationale: NFR Requirements skipped; no NFR patterns to incorporate.
- [ ] Infrastructure Design — **SKIP**
  - Rationale: Local SQLite file, no cloud resources, no deployment infrastructure to design.
- [ ] Code Generation — **EXECUTE** (always)
  - Rationale: Full implementation of all project files.
- [ ] Build and Test — **EXECUTE** (always)
  - Rationale: Build instructions, run instructions, and test scenarios needed.

### OPERATIONS PHASE

- [ ] Operations — PLACEHOLDER
  - Rationale: Local-only app; no deployment or monitoring workflows needed at this stage.

---

## Stages Summary

| Stage | Decision | Rationale |
|---|---|---|
| Workspace Detection | COMPLETED | Greenfield confirmed |
| Reverse Engineering | SKIPPED | Greenfield |
| Requirements Analysis | COMPLETED | Full requirements captured |
| User Stories | SKIP | Single-user CRUD, no complex personas |
| Workflow Planning | IN PROGRESS | This stage |
| Application Design | EXECUTE | New multi-component greenfield project |
| Units Generation | SKIP | Single cohesive unit, no decomposition needed |
| Functional Design | EXECUTE | New data model + business logic |
| NFR Requirements | SKIP | Tech stack fully determined |
| NFR Design | SKIP | NFR Requirements skipped |
| Infrastructure Design | SKIP | Local SQLite, no cloud infra |
| Code Generation | EXECUTE | Always |
| Build and Test | EXECUTE | Always |
| Operations | PLACEHOLDER | Future expansion |

**Stages to Execute**: 5 (Application Design, Functional Design, Code Generation, Build and Test + Workflow Planning now)
**Stages to Skip**: 6 (Reverse Engineering, User Stories, Units Generation, NFR Requirements, NFR Design, Infrastructure Design)

---

## Estimated Timeline

| Stage | Estimated Effort |
|---|---|
| Application Design | 1 session |
| Functional Design | 1 session |
| Code Generation | 1–2 sessions |
| Build and Test | 1 session |
| **Total** | **4–5 sessions** |

---

## Success Criteria

- **Primary Goal**: Working local web app where a fresh graduate can enter their details and get a formatted resume + portfolio page with PDF download
- **Key Deliverables**:
  - `app.py` — Flask routes
  - `database.py` — SQLite CRUD (already generated)
  - `templates/index.html` — Input form
  - `templates/view.html` — Resume + Portfolio view
  - `static/css/style.css` — Main styles
  - `static/css/print.css` — PDF print styles
  - `static/js/form.js` — Client-side validation + pre-population
  - `requirements.txt` — Dependencies
  - `README.md` — Setup and run instructions
- **Quality Gates**:
  - Form submits and data persists to SQLite
  - Resume and portfolio render correctly from stored data
  - Edit flow (re-submit) overwrites data correctly
  - PDF download produces clean output via browser print
  - GitHub/LinkedIn links display only when provided
