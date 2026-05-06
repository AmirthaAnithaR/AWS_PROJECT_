# Application Design — Consolidated
# Resume + Portfolio Builder

---

## Architecture Overview

The application follows a simple **3-tier architecture** running entirely on localhost:

```
+---------------------------+
|   Presentation Tier       |
|   HTML/CSS/JS             |
|   index.html, view.html   |
|   style.css, print.css    |
|   form.js                 |
+---------------------------+
            |  HTTP (Flask renders templates)
+---------------------------+
|   Application Tier        |
|   Python / Flask          |
|   app.py                  |
|   (routes + orchestration)|
+---------------------------+
            |  sqlite3 (stdlib)
+---------------------------+
|   Data Tier               |
|   SQLite                  |
|   database.py             |
|   resume_portfolio.db     |
+---------------------------+
```

**Pattern**: Server-side rendering (Jinja2). No REST API, no JavaScript framework. Browser submits HTML forms; Flask renders full HTML pages in response.

---

## Components Summary

| Component | File | Tier | Role |
|---|---|---|---|
| Database Layer | `database.py` | Data | SQLite CRUD — init, save, get, update |
| Flask App | `app.py` | Application | Routes, orchestration, template rendering |
| Form Template | `templates/index.html` | Presentation | User input form, pre-populated on edit |
| View Template | `templates/view.html` | Presentation | Resume + Portfolio display, PDF trigger |
| Main CSS | `static/css/style.css` | Presentation | Screen styles — layout, colors, typography |
| Print CSS | `static/css/print.css` | Presentation | Print/PDF overrides — hide nav, clean layout |
| Form JS | `static/js/form.js` | Presentation | Client-side validation, error messages |

---

## Flask Routes

| Route | Method | Handler | Description |
|---|---|---|---|
| `/` | GET | `index()` | Render form; pre-populate if profile exists |
| `/save` | POST | `save()` | Process submission; save or update; redirect to `/view` |
| `/view` | GET | `view()` | Render resume+portfolio; redirect to `/` if no data |

---

## SQLite Schema

**Table**: `profile` (single row, `id = 1`)

```sql
CREATE TABLE IF NOT EXISTS profile (
    id              INTEGER PRIMARY KEY,   -- Always 1
    name            TEXT NOT NULL,
    email           TEXT NOT NULL,
    phone           TEXT NOT NULL,
    github_url      TEXT,                  -- Optional
    linkedin_url    TEXT,                  -- Optional
    education       TEXT,
    skills          TEXT,
    project1_title  TEXT,
    project1_desc   TEXT,
    project1_url    TEXT,                  -- Optional
    project2_title  TEXT,
    project2_desc   TEXT,
    project2_url    TEXT,                  -- Optional
    project3_title  TEXT,
    project3_desc   TEXT,
    project3_url    TEXT,                  -- Optional
    cert1_name      TEXT,
    cert1_org       TEXT,
    cert1_year      TEXT,
    cert2_name      TEXT,
    cert2_org       TEXT,
    cert2_year      TEXT,
    cert3_name      TEXT,
    cert3_org       TEXT,
    cert3_year      TEXT
);
```

---

## Form Submission Flow

```
1. User opens http://localhost:5000/
2. Flask index() calls get_data()
   - First visit: returns None → empty form rendered
   - Return visit: returns dict → form pre-populated
3. User fills/edits form fields
4. form.js validates on submit:
   - Required: name, email, phone (non-empty)
   - Format: email regex, URL regex for github/linkedin
   - Blocks submission if invalid; shows inline errors
5. Browser POSTs to /save
6. Flask save() extracts all fields from request.form
7. save() calls get_data():
   - None → save_data(data)   [INSERT]
   - dict → update_data(data) [UPDATE]
8. _fill_defaults() converts empty strings to None
9. Redirect 302 to /view
10. Flask view() calls get_data() → renders view.html
```

---

## Optional Field Handling (GitHub / LinkedIn)

**In the form** (`index.html`):
- Fields are present but not marked `required`
- Pre-populated with existing value or empty string
- `form.js` validates URL format only if the field is non-empty

**In the database** (`database.py`):
- `_fill_defaults()` converts `""` → `None`
- Stored as `NULL` in SQLite when not provided

**In the view** (`view.html`):
- Jinja2 conditional: `{% if profile.github_url %}` wraps the link element
- If `NULL` / falsy → link element is not rendered at all
- Applies to: `github_url`, `linkedin_url`, `project1_url`, `project2_url`, `project3_url`

---

## Template Interactions

### index.html ← Flask context: `profile` (dict or None)

```
Field pre-population pattern:
  value="{{ profile.name if profile else '' }}"
  value="{{ profile.github_url or '' }}"

Textarea pre-population:
  {{ profile.education if profile else '' }}
```

### view.html ← Flask context: `profile` (dict, always present)

```
Resume section:
  {{ profile.name }}
  {{ profile.email }} | {{ profile.phone }}
  {% if profile.github_url %}<a href="{{ profile.github_url }}">GitHub</a>{% endif %}
  {% if profile.linkedin_url %}<a href="{{ profile.linkedin_url }}">LinkedIn</a>{% endif %}
  {{ profile.education }}
  {{ profile.skills }}
  Projects loop (3 fixed):
    {{ profile.project1_title }} — {{ profile.project1_desc }}
    {% if profile.project1_url %}<a href="{{ profile.project1_url }}">Link</a>{% endif %}
  Certifications loop (3 fixed):
    {{ profile.cert1_name }}, {{ profile.cert1_org }}, {{ profile.cert1_year }}

Portfolio section (same data, different layout):
  About Me: name, email, phone, github, linkedin
  Education: profile.education
  Skills: profile.skills (rendered as tags/badges)
  Projects: same 3 projects
  Contact: email, phone, github, linkedin
```

---

## PDF Export Design

- "Download as PDF" button calls `window.print()` via inline `onclick`
- `print.css` loaded in `view.html` with `media="print"`
- Print CSS rules:
  - Hide: `nav`, `.btn-download`, `.btn-edit`, `.portfolio-section` (portfolio not in PDF)
  - Resume section: full width, clean margins, no background colors
  - Page break prevention: `page-break-inside: avoid` on each section

---

## Component Responsibilities (Summary)

| Component | Does | Does NOT |
|---|---|---|
| `database.py` | All DB I/O | Know about HTTP, Flask, or HTML |
| `app.py` | Route handling, orchestration | Contain business logic or SQL |
| `index.html` | Render form, pre-populate | Validate (that's form.js) |
| `view.html` | Display data, trigger print | Fetch data (Flask passes it) |
| `style.css` | Screen layout and colors | Affect print output |
| `print.css` | Print/PDF layout | Affect screen display |
| `form.js` | Client-side validation | Submit the form or call Flask |

---

## Folder Structure

```
resume-portfolio-builder/
|
+-- app.py                    # Flask routes + orchestration
+-- database.py               # SQLite CRUD (already generated)
+-- requirements.txt          # Flask dependency
+-- README.md                 # Setup and run instructions
|
+-- templates/
|   +-- index.html            # Input form
|   +-- view.html             # Resume + Portfolio view
|
+-- static/
|   +-- css/
|   |   +-- style.css         # Screen styles
|   |   +-- print.css         # Print/PDF styles
|   +-- js/
|       +-- form.js           # Client-side validation
|
+-- resume_portfolio.db       # Auto-created by init_db() on first run
+-- aidlc-docs/               # AI-DLC docs (not application code)
```
