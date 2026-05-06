# Business Logic Model
# Resume + Portfolio Builder

---

## Core Workflows

### Workflow 1: First-Time Profile Creation

```
TRIGGER: User visits / for the first time

1. index() calls get_data()
   RESULT: None (no profile exists)

2. index() renders index.html with profile=None
   RESULT: Empty form displayed

3. User fills all required fields + optional fields
   RESULT: Browser has form data ready

4. form.js validates on submit:
   - name non-empty?          YES → continue | NO → show error, block
   - email non-empty?         YES → continue | NO → show error, block
   - phone non-empty?         YES → continue | NO → show error, block
   - email valid format?      YES → continue | NO → show error, block
   - github_url non-empty?    YES → validate URL format | NO → skip
   - linkedin_url non-empty?  YES → validate URL format | NO → skip
   - project URLs non-empty?  YES → validate URL format | NO → skip
   ALL PASS → form submits

5. save() receives POST /save
   - Extracts all fields from request.form (strip whitespace)
   - Calls get_data() → None
   - Calls save_data(data)
     - _fill_defaults() converts "" → None
     - INSERT INTO profile (id=1, ...) VALUES (...)
   - Returns redirect("/view")

6. view() receives GET /view
   - Calls get_data() → profile dict
   - Renders view.html with profile=profile
   RESULT: Resume + Portfolio page displayed
```

---

### Workflow 2: Edit Existing Profile

```
TRIGGER: User navigates back to /

1. index() calls get_data()
   RESULT: profile dict (data exists)

2. index() renders index.html with profile=profile
   RESULT: Form pre-populated with existing values

3. User modifies any fields and submits

4. form.js validates (same rules as Workflow 1)

5. save() receives POST /save
   - Extracts all fields from request.form
   - Calls get_data() → profile dict (exists)
   - Calls update_data(data)
     - _fill_defaults() converts "" → None
     - UPDATE profile SET ... WHERE id = 1
   - Returns redirect("/view")

6. view() renders updated resume + portfolio
   RESULT: Updated data displayed
```

---

### Workflow 3: View Resume + Portfolio

```
TRIGGER: User navigates to /view

1. view() calls get_data()
   CASE A: profile dict exists
     - Renders view.html with profile=profile
     - Template renders resume section (all fields)
     - Template renders portfolio section (same data, different layout)
     - Optional fields rendered conditionally:
         {% if profile.github_url %} → show GitHub link
         {% if profile.linkedin_url %} → show LinkedIn link
         {% if profile.projectN_url %} → show project link
     RESULT: Full resume + portfolio page

   CASE B: None (no data yet)
     - Returns redirect("/")
     RESULT: User sent back to empty form
```

---

### Workflow 4: PDF Download

```
TRIGGER: User clicks "Download as PDF" button on /view

1. Button onclick calls window.print()
2. Browser opens OS print dialog
3. print.css @media print rules activate:
   - nav { display: none }
   - .btn-download { display: none }
   - .btn-edit { display: none }
   - .portfolio-section { display: none }
   - .resume-section { width: 100%; margin: 0 }
4. User selects "Save as PDF" in print dialog
RESULT: Clean resume PDF saved to user's machine
```

---

## Data Transformation Map

| Stage | Input | Transformation | Output |
|---|---|---|---|
| Form submit | `request.form` multidict | `.get(key, "").strip()` | Raw Python dict |
| DB normalization | Raw dict with possible `""` | `_fill_defaults()`: `"" → None` | Clean dict with `None` for optional empties |
| DB insert/update | Clean dict | Named parameter SQL | SQLite row |
| DB retrieval | SQLite row | `dict(row)` via `row_factory` | Plain Python dict |
| Template render | Profile dict | Jinja2 `{{ }}` and `{% if %}` | HTML string |

---

## Error Scenarios

| Scenario | Detection | Handling |
|---|---|---|
| Required field empty | `form.js` on submit | Block submit; show inline error |
| Invalid email format | `form.js` regex | Block submit; show inline error |
| Invalid URL format | `form.js` regex (optional fields only) | Block submit; show inline error |
| View page with no data | `view()` checks `get_data() is None` | Redirect to `/` |
| DB file missing | `init_db()` on startup | SQLite creates file automatically |
| DB error on save/update | Python exception | Unhandled (beginner scope); Flask shows 500 error page |

---

## Skills Rendering Logic

The `skills` field is stored as a single free-text string (comma or newline separated).

**In the resume section**: Displayed as plain text paragraph.

**In the portfolio section**: Split on commas and newlines, rendered as individual badge/tag elements for visual appeal.

```python
# In Jinja2 template (portfolio skills section):
{% for skill in profile.skills.replace('\n', ',').split(',') %}
  {% set skill = skill.strip() %}
  {% if skill %}
    <span class="skill-badge">{{ skill }}</span>
  {% endif %}
{% endfor %}
```
