# Services Design
# Resume + Portfolio Builder

---

## Service: Profile Service (orchestrated inside `app.py`)

This application is simple enough that a dedicated service layer file is not needed.
The orchestration logic lives directly in the Flask route handlers in `app.py`.
The pattern is: **Route Handler → Database Layer → Template**.

### Orchestration Flow: Form Submission

```
Browser POST /save
    |
    v
app.py: save()
    |-- Extract all fields from request.form into a dict
    |-- Call get_data() to check if profile already exists
    |       |-- EXISTS  --> call update_data(data)   [overwrite]
    |       |-- MISSING --> call save_data(data)     [insert]
    |-- Redirect to GET /view
    |
    v
Browser GET /view
    |
    v
app.py: view()
    |-- Call get_data()
    |-- Pass profile dict to view.html template
    v
Browser renders resume + portfolio page
```

### Orchestration Flow: Edit (Re-submit)

```
Browser GET /
    |
    v
app.py: index()
    |-- Call get_data()
    |-- Pass profile dict to index.html (form pre-populated)
    v
User edits fields and submits
    |
    v
[Same as Form Submission flow above — update_data() is called]
```

### Orchestration Flow: First-Time Visit

```
Browser GET /
    |
    v
app.py: index()
    |-- Call get_data() → returns None
    |-- Pass None to index.html (empty form)
    v
User fills form and submits → save_data() called
```

### Orchestration Flow: View with No Data

```
Browser GET /view
    |
    v
app.py: view()
    |-- Call get_data() → returns None
    |-- Redirect to GET /
    v
User sees empty form (no data yet)
```

---

## Service: Form Field Extraction

Handled inline in `app.py save()`. Extracts all expected keys from `request.form`:

```python
data = {
    "name":            request.form.get("name", "").strip(),
    "email":           request.form.get("email", "").strip(),
    "phone":           request.form.get("phone", "").strip(),
    "github_url":      request.form.get("github_url", "").strip(),
    "linkedin_url":    request.form.get("linkedin_url", "").strip(),
    "education":       request.form.get("education", "").strip(),
    "skills":          request.form.get("skills", "").strip(),
    "project1_title":  request.form.get("project1_title", "").strip(),
    "project1_desc":   request.form.get("project1_desc", "").strip(),
    "project1_url":    request.form.get("project1_url", "").strip(),
    # ... project2, project3, cert1, cert2, cert3 follow same pattern
}
```

`_fill_defaults()` in `database.py` then converts empty strings to `None` before SQL execution.

---

## Service: PDF Export

No backend service needed. PDF export is handled entirely client-side:

```
User clicks "Download as PDF" button
    |
    v
JavaScript: window.print()
    |
    v
Browser opens print dialog
    |-- print.css hides nav, buttons, portfolio section
    |-- Resume section fills page cleanly
    v
User saves as PDF via browser dialog
```
