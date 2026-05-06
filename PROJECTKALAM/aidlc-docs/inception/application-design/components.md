# Component Definitions
# Resume + Portfolio Builder

---

## Component 1: Database Layer (`database.py`)

**Purpose**: All SQLite interactions — schema creation, data persistence, retrieval, and updates.

**Responsibilities**:
- Define and create the `profile` table on startup
- Insert a new profile record (first-time use)
- Retrieve the stored profile record
- Overwrite the profile record on re-submit
- Normalize optional fields (empty string → NULL)

**Interface**: Pure Python functions, no Flask dependency. Can be imported and tested independently.

**Key Functions**:
- `init_db()` — Create table if not exists
- `save_data(data: dict)` — INSERT profile row (id=1)
- `get_data() -> dict | None` — SELECT profile row
- `update_data(data: dict)` — UPDATE profile row (id=1)
- `_fill_defaults(data: dict) -> dict` — Internal normalization helper

---

## Component 2: Flask Application (`app.py`)

**Purpose**: HTTP request handling — routing, form processing, template rendering, and DB orchestration.

**Responsibilities**:
- Initialize the database on startup
- Serve the input form (pre-populated if data exists)
- Accept and validate form POST submissions
- Decide save vs. update based on existing data
- Redirect to the view page after successful save
- Render the resume + portfolio view page
- Handle missing data gracefully (redirect to form)

**Interface**: Flask routes exposed over HTTP on `localhost:5000`.

**Routes**:
- `GET /` — Render form (pre-populated if profile exists)
- `POST /save` — Process form submission, save/update DB, redirect to `/view`
- `GET /view` — Render resume + portfolio page (redirect to `/` if no data)

---

## Component 3: Input Form Template (`templates/index.html`)

**Purpose**: HTML form for collecting all user profile data.

**Responsibilities**:
- Render all form fields (personal info, education, skills, 3 projects, 3 certifications)
- Include optional GitHub and LinkedIn URL fields
- Pre-populate fields with existing data when editing
- Provide client-side validation feedback
- Submit data via POST to `/save`

**Interface**: Jinja2 template receiving `profile` dict (or `None`) from Flask.

---

## Component 4: Resume + Portfolio View Template (`templates/view.html`)

**Purpose**: Display the formatted resume and portfolio from stored data on a single page.

**Responsibilities**:
- Render resume section: personal info, education, skills, projects, certifications
- Render portfolio section: About Me, Education, Skills, Projects, Contact
- Show GitHub/LinkedIn links only when present (conditional rendering)
- Provide "Download as PDF" button (triggers browser print)
- Provide "Edit" navigation link back to the form
- Apply print-friendly layout via `print.css`

**Interface**: Jinja2 template receiving `profile` dict from Flask.

---

## Component 5: Main Stylesheet (`static/css/style.css`)

**Purpose**: Visual styling for all screen-rendered pages.

**Responsibilities**:
- Define color palette (white background, navy/teal accents, light grey secondary)
- Style the navigation bar
- Style the input form (layout, spacing, field grouping)
- Style the resume section (clean, professional)
- Style the portfolio section (visually distinct from resume)
- Style optional link badges (GitHub, LinkedIn)

---

## Component 6: Print Stylesheet (`static/css/print.css`)

**Purpose**: Override screen styles for clean PDF output via browser print.

**Responsibilities**:
- Hide navigation, buttons, and non-resume elements when printing
- Ensure resume section fills the page cleanly
- Set appropriate font sizes and margins for print
- Prevent page breaks inside sections

---

## Component 7: Form JavaScript (`static/js/form.js`)

**Purpose**: Client-side form validation and UX enhancements.

**Responsibilities**:
- Validate required fields (name, email, phone) before submission
- Show inline error messages for empty required fields
- Validate email format
- Validate URL format for optional GitHub/LinkedIn fields
- Prevent form submission if validation fails
