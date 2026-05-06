# Component Dependencies
# Resume + Portfolio Builder

---

## Dependency Matrix

| Component | Depends On | Used By |
|---|---|---|
| `database.py` | Python `sqlite3` (stdlib), `os` (stdlib) | `app.py` |
| `app.py` | `database.py`, Flask, `templates/` | Browser (HTTP) |
| `templates/index.html` | `static/css/style.css`, `static/js/form.js` | `app.py` (renders it) |
| `templates/view.html` | `static/css/style.css`, `static/css/print.css` | `app.py` (renders it) |
| `static/css/style.css` | — | `index.html`, `view.html` |
| `static/css/print.css` | — | `view.html` |
| `static/js/form.js` | — | `index.html` |

---

## Data Flow Diagram

```
+------------------+        HTTP GET /          +-------------------+
|                  | <------------------------- |                   |
|   Browser        |                            |   app.py          |
|   (User)         |   Rendered index.html  --> |   Flask Routes    |
|                  |                            |                   |
|                  |        HTTP POST /save     |   index()  -----> get_data()
|                  | -------------------------> |   save()   -----> get_data()
|                  |                            |               +-> save_data()
|                  |   Redirect to /view    <-- |               +-> update_data()
|                  |                            |   view()   -----> get_data()
|                  |        HTTP GET /view      |                   |
|                  | -------------------------> |                   |
|                  |   Rendered view.html   <-- |                   |
+------------------+                            +-------------------+
                                                         |
                                                         | import
                                                         v
                                                +-------------------+
                                                |   database.py     |
                                                |                   |
                                                |   init_db()       |
                                                |   get_data()      |
                                                |   save_data()     |
                                                |   update_data()   |
                                                +-------------------+
                                                         |
                                                         | sqlite3
                                                         v
                                                +-------------------+
                                                | resume_portfolio  |
                                                |     .db           |
                                                | (SQLite file)     |
                                                +-------------------+
```

---

## Template Rendering Flow

```
app.py index()
    |-- get_data() -> profile (dict or None)
    |-- render_template("index.html", profile=profile)
            |
            v
    index.html
        |-- Links: style.css
        |-- Links: form.js
        |-- Jinja2: {{ profile.name if profile else '' }}
        |-- Jinja2: {{ profile.github_url or '' }}  (optional fields)

app.py view()
    |-- get_data() -> profile (dict)
    |-- render_template("view.html", profile=profile)
            |
            v
    view.html
        |-- Links: style.css
        |-- Links: print.css
        |-- Jinja2: {% if profile.github_url %} ... {% endif %}
        |-- Jinja2: {% if profile.linkedin_url %} ... {% endif %}
        |-- Jinja2: {% if profile.project1_url %} ... {% endif %}
        |-- JS: window.print() on "Download as PDF" click
```

---

## Communication Patterns

| Pattern | Where Used | Description |
|---|---|---|
| Direct function call | `app.py` → `database.py` | Synchronous Python function calls; no async needed |
| HTTP request/response | Browser → `app.py` | Standard Flask GET/POST; redirects after POST |
| Jinja2 template rendering | `app.py` → templates | Server-side rendering; profile dict passed as context |
| Browser event + JS | `form.js` → form DOM | Client-side validation on submit event |
| Browser print API | `view.html` → browser | `window.print()` triggers OS print dialog |

---

## Coupling Analysis

| Coupling | Type | Notes |
|---|---|---|
| `app.py` ↔ `database.py` | Loose | Only depends on 4 public functions; easy to swap DB layer |
| `app.py` ↔ templates | Loose | Only passes `profile` dict; templates are independent |
| `index.html` ↔ `form.js` | Loose | JS targets field IDs; no tight coupling to Flask |
| `view.html` ↔ `print.css` | Loose | CSS class-based; no JS dependency for PDF |
| `database.py` ↔ SQLite | Direct | Intentional; sqlite3 is stdlib, no abstraction needed for this scope |
