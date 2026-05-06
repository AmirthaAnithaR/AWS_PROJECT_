# Business Rules
# Resume + Portfolio Builder

---

## BR-01: Required Field Validation

**Rule**: A profile cannot be saved unless `name`, `email`, and `phone` are all non-empty strings after stripping whitespace.

**Enforcement**: Two layers:
1. **Client-side** (`form.js`): Blocks form submission and shows inline error messages
2. **Server-side** (`app.py`): Strips whitespace from all fields before passing to DB layer

**Behaviour on violation**: Form submission is blocked; user sees error message next to the offending field.

---

## BR-02: Email Format Validation

**Rule**: The `email` field must match a valid email pattern (`user@domain.tld`).

**Enforcement**: Client-side only (`form.js` regex check). Server stores whatever passes client validation.

**Regex**: `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`

---

## BR-03: Optional URL Format Validation

**Rule**: If `github_url` or `linkedin_url` is provided (non-empty), it must begin with `http://` or `https://`.

**Enforcement**: Client-side only (`form.js`). Empty values are always accepted.

**Regex**: `/^https?:\/\/.+/`

**Same rule applies to**: `project1_url`, `project2_url`, `project3_url`

---

## BR-04: Save vs. Update Decision

**Rule**: On every form submission:
- If no profile exists in the database → INSERT (save_data)
- If a profile already exists → UPDATE (update_data)

**Enforcement**: `app.py save()` calls `get_data()` first to determine which path to take.

**Rationale**: Keeps the DB layer simple (no UPSERT complexity); the application layer owns this decision.

---

## BR-05: Empty String to NULL Normalization

**Rule**: Optional fields submitted as empty strings must be stored as `NULL` in SQLite, not as empty strings.

**Enforcement**: `database.py _fill_defaults()` converts `""` → `None` for all fields before SQL execution.

**Rationale**: Allows Jinja2 templates to use `{% if profile.github_url %}` cleanly (NULL is falsy in Python; empty string is truthy).

---

## BR-06: Optional Field Conditional Display

**Rule**: GitHub URL, LinkedIn URL, and project URLs are only rendered in templates if their value is truthy (non-NULL, non-empty).

**Enforcement**: Jinja2 `{% if %}` blocks in `view.html` and `index.html`.

**Applies to**: `github_url`, `linkedin_url`, `project1_url`, `project2_url`, `project3_url`

---

## BR-07: Single Profile Constraint

**Rule**: The database always holds at most one profile row (`id = 1`). There is no multi-user support.

**Enforcement**: `save_data()` always inserts with `id = 1`. `update_data()` always updates `WHERE id = 1`.

---

## BR-08: Form Pre-population on Edit

**Rule**: When a user navigates to the form page and a profile already exists, all form fields must be pre-populated with the stored values.

**Enforcement**: `app.py index()` passes the profile dict to `index.html`; template uses `{{ profile.field if profile else '' }}` pattern.

---

## BR-09: Redirect After POST

**Rule**: After a successful form submission (save or update), the application must redirect to `/view` (POST-Redirect-GET pattern).

**Enforcement**: `app.py save()` returns `redirect("/view")` after DB operation.

**Rationale**: Prevents duplicate form submissions on browser refresh.

---

## BR-10: View Page Guard

**Rule**: If a user navigates to `/view` before any profile has been saved, they must be redirected to `/` (the form).

**Enforcement**: `app.py view()` checks `get_data()` result; redirects to `/` if `None`.

---

## BR-11: PDF Scope

**Rule**: When the user triggers "Download as PDF", only the resume section is included in the print output. The portfolio section, navigation bar, and action buttons are hidden.

**Enforcement**: `print.css` uses `@media print` rules with `display: none` on `.portfolio-section`, `nav`, `.btn-download`, `.btn-edit`.
