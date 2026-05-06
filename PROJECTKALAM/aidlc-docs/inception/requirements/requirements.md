# Requirements Document
# Resume + Portfolio Builder

---

## Intent Analysis Summary

| Field | Value |
|---|---|
| **User Request** | Build a beginner-friendly Resume + Portfolio Builder web application |
| **Request Type** | New Project (Greenfield) |
| **Scope Estimate** | Multiple Components (form, backend API, resume view, portfolio view, PDF export, SQLite DB) |
| **Complexity Estimate** | Moderate — clear implementation path with several interacting components |
| **Target Users** | Fresh graduates and entry-level job seekers |
| **Deployment** | Local machine (run via Python, open in browser) |

---

## Functional Requirements

### FR-01: User Input Form
- The application SHALL provide a single HTML form to collect the following user details:
  - Full Name (text, required)
  - Email Address (text, required)
  - Phone Number (text, required)
  - Education (text area — institution, degree, year)
  - Skills (text area — comma-separated or line-by-line)
  - Projects (fixed 3 entries — each with: title, description, link/URL optional)
  - Certifications (fixed 3 entries — each with: name, issuing organization, year)
- GitHub Profile URL (text, optional)
- LinkedIn Profile URL (text, optional)
- The form SHALL validate required fields before submission (Name, Email, Phone)
- GitHub and LinkedIn fields SHALL be optional — the form submits successfully without them
- The form SHALL be accessible from the application's home/index page

### FR-02: Data Persistence
- The application SHALL store submitted user data in a local SQLite database
- The application SHALL support basic editing: re-submitting the form SHALL overwrite the previously stored data
- No user login or authentication is required
- The application is single-user (one active profile at a time)

### FR-03: Resume View
- The application SHALL generate and display a clean, formatted resume page from stored data
- The resume SHALL include all collected sections: Personal Info (including GitHub/LinkedIn links if provided), Education, Skills, Projects, Certifications
- The resume layout SHALL be clean and print-friendly

### FR-04: PDF Download
- The application SHALL provide a "Download as PDF" button on the resume page
- PDF generation SHALL use the browser's built-in print-to-PDF functionality (simplest beginner-friendly approach — no extra Python library required)
- A print-optimized CSS stylesheet SHALL be included to ensure clean PDF output

### FR-05: Portfolio Webpage
- The application SHALL generate a personal portfolio webpage from the same stored data
- The portfolio SHALL be displayed on the same page as the resume, organized into clearly labeled sections:
  - About Me (name, email, phone, GitHub link if provided, LinkedIn link if provided)
  - Education
  - Skills
  - Projects
  - Contact (email, phone, GitHub link if provided, LinkedIn link if provided)
- The portfolio sections SHALL be visually distinct from the resume section (e.g., via headings or dividers)

### FR-06: Navigation
- The application SHALL provide simple navigation between:
  - Home / Input Form page
  - Resume + Portfolio view page
- Navigation links SHALL be present in the page header or navbar

---

## Non-Functional Requirements

### NFR-01: Technology Stack
| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Backend | Python (Flask framework) |
| Database | SQLite (via Python's built-in `sqlite3` module) |
| PDF Export | Browser print-to-PDF (CSS `@media print`) |

### NFR-02: Code Quality
- All code SHALL be modular — each concern in its own file/module
- All functions and modules SHALL include inline comments explaining their purpose
- Code SHALL follow beginner-friendly patterns (no advanced abstractions)
- Python code SHALL follow PEP 8 style guidelines

### NFR-03: Design & Usability
- The UI SHALL use a simple, clean color palette (AI-selected: white background, navy/teal accents, light grey secondary)
- Font SHALL be a standard web-safe or Google Font (e.g., Roboto or Open Sans)
- Layout SHALL be responsive enough to display correctly on a standard desktop browser
- No complex animations or JavaScript frameworks required

### NFR-04: Performance
- The application SHALL respond to form submissions and page loads within 2 seconds on a local machine
- SQLite queries SHALL be simple and performant for single-user use

### NFR-05: Maintainability
- The project SHALL follow a clear folder structure separating frontend, backend, and database concerns
- Each module SHALL have a single, well-defined responsibility

### NFR-06: Portability
- The application SHALL run on Windows, macOS, and Linux with Python 3.8+
- Dependencies SHALL be minimal and listed in a `requirements.txt` file
- Setup SHALL require only: `pip install -r requirements.txt` followed by `python app.py`

---

## User Scenarios

### Scenario 1: First-Time User
1. User runs `python app.py` and opens `http://localhost:5000` in browser
2. User fills in the form with their personal, education, skills, projects, and certifications
3. User clicks "Generate Resume & Portfolio"
4. Application saves data to SQLite and redirects to the resume/portfolio view page
5. User sees their formatted resume and portfolio on the same page
6. User clicks "Download as PDF" and saves their resume

### Scenario 2: Editing Existing Data
1. User navigates back to the home/form page
2. The form is pre-populated with previously saved data
3. User updates any fields and re-submits
4. Application overwrites the stored data and refreshes the resume/portfolio view

### Scenario 3: Viewing Portfolio
1. User scrolls down the resume/portfolio page
2. User sees the portfolio sections (About Me, Education, Skills, Projects, Contact) below the resume

---

## Out of Scope
- User authentication / login system
- Multi-user support
- Cloud deployment
- Dynamic add/remove of project or certification rows (fixed at 3 each)
- Email sending or contact form functionality
- Mobile-responsive design (desktop browser only)
- Advanced PDF formatting beyond browser print CSS

---

## Sample Test Data

```
Name:          Ayesha Khan
Email:         ayesha.khan@email.com
Phone:         +92-300-1234567
GitHub:        https://github.com/ayeshakhan (optional)
LinkedIn:      https://linkedin.com/in/ayeshakhan (optional)
Education:     BS Computer Science, FAST-NUCES, 2024
Skills:        Python, HTML, CSS, JavaScript, SQL, Git
Projects:
  1. Student Portal — A web app for managing student records (Django, SQLite)
  2. Weather App — Fetches live weather data using OpenWeatherMap API (Python, Flask)
  3. Portfolio Website — Static personal portfolio built with HTML/CSS
Certifications:
  1. Python for Everybody — Coursera, 2023
  2. Web Development Bootcamp — Udemy, 2023
  3. SQL Basics — Khan Academy, 2022
```

---

## Folder Structure (Proposed)

```
resume-portfolio-builder/
|
+-- app.py                    # Flask application entry point
+-- requirements.txt          # Python dependencies
+-- database.py               # SQLite database setup and queries
+-- README.md                 # Setup and run instructions
|
+-- templates/                # HTML templates (Jinja2)
|   +-- index.html            # Home page with input form
|   +-- view.html             # Resume + Portfolio view page
|
+-- static/
|   +-- css/
|   |   +-- style.css         # Main stylesheet
|   |   +-- print.css         # Print/PDF stylesheet
|   +-- js/
|       +-- form.js           # Form validation and dynamic behavior
|
+-- aidlc-docs/               # AI-DLC documentation (not application code)
```

---

## Step-by-Step Implementation Plan (High Level)

1. **Setup**: Create project folder, virtual environment, install Flask
2. **Database**: Create `database.py` with SQLite schema and CRUD functions
3. **Backend**: Create `app.py` with Flask routes (home, save, view)
4. **Form Template**: Create `index.html` with the input form
5. **View Template**: Create `view.html` with resume + portfolio sections
6. **Styling**: Create `style.css` (main) and `print.css` (PDF-friendly)
7. **Form JS**: Create `form.js` for client-side validation and pre-population
8. **Test**: Run with sample data, verify PDF download, verify edit flow
