# Component Methods
# Resume + Portfolio Builder

---

## database.py

| Method | Signature | Input | Output | Purpose |
|---|---|---|---|---|
| `init_db` | `init_db() -> None` | — | None | Create `profile` table if not exists; called once at app startup |
| `get_connection` | `get_connection() -> sqlite3.Connection` | — | Connection with `row_factory` set | Open DB connection; used internally by all CRUD functions |
| `save_data` | `save_data(data: dict) -> None` | Profile dict with all field keys | None | INSERT new row with id=1; first-time use only |
| `get_data` | `get_data() -> dict \| None` | — | Profile dict or None | SELECT row id=1; returns None if no profile saved yet |
| `update_data` | `update_data(data: dict) -> None` | Profile dict with all field keys | None | UPDATE all columns for row id=1; re-submit / edit flow |
| `_fill_defaults` | `_fill_defaults(data: dict) -> dict` | Raw form data dict | Normalized dict | Ensure all keys present; convert empty strings to None |

---

## app.py — Flask Routes

| Route | Method | Handler Function | Input | Output | Purpose |
|---|---|---|---|---|---|
| `/` | GET | `index()` | — | Rendered `index.html` | Show form; pass existing profile (or None) to template |
| `/save` | POST | `save()` | `request.form` multidict | Redirect to `/view` | Validate, save or update profile, redirect |
| `/view` | GET | `view()` | — | Rendered `view.html` or redirect | Show resume+portfolio; redirect to `/` if no data |

### Handler Details

**`index()`**
```
profile = get_data()          # None on first visit
render_template("index.html", profile=profile)
```

**`save()`**
```
data = extract_form_fields(request.form)   # build dict from POST fields
existing = get_data()
if existing:
    update_data(data)
else:
    save_data(data)
redirect("/view")
```

**`view()`**
```
profile = get_data()
if not profile:
    redirect("/")
render_template("view.html", profile=profile)
```

---

## templates/index.html — Template Variables

| Variable | Type | Source | Usage |
|---|---|---|---|
| `profile` | `dict \| None` | Flask `index()` | Pre-populate all form fields; `None` on first visit |
| `profile.name` | `str` | DB | `value="{{ profile.name if profile }}"` |
| `profile.github_url` | `str \| None` | DB | `value="{{ profile.github_url or '' }}"` |
| *(all other fields follow same pattern)* | | | |

---

## templates/view.html — Template Variables

| Variable | Type | Source | Usage |
|---|---|---|---|
| `profile` | `dict` | Flask `view()` | Render all resume and portfolio sections |
| `profile.github_url` | `str \| None` | DB | `{% if profile.github_url %}` — conditional link render |
| `profile.linkedin_url` | `str \| None` | DB | `{% if profile.linkedin_url %}` — conditional link render |
| `profile.project1_url` | `str \| None` | DB | `{% if profile.project1_url %}` — optional project link |

---

## static/js/form.js — Functions

| Function | Signature | Purpose |
|---|---|---|
| `validateForm` | `validateForm(event) -> bool` | Main validation handler; called on form submit; returns false to block if invalid |
| `validateRequired` | `validateRequired(fieldId) -> bool` | Check a required field is not empty; show/hide error span |
| `validateEmail` | `validateEmail(value) -> bool` | Regex check for valid email format |
| `validateUrl` | `validateUrl(value) -> bool` | Regex check for valid URL (http/https); used for GitHub/LinkedIn |
| `clearErrors` | `clearErrors() -> void` | Remove all error messages before re-validating |
