# Requirements Verification Questions
# Resume + Portfolio Builder

Please answer each question by filling in the letter choice after the `[Answer]:` tag.
If none of the options match your needs, choose the last option (Other) and describe your preference.
Let me know when you're done.

---

## Question 1
Who is the primary target user of this application?

A) Students (high school / undergraduate)
B) Fresh graduates / entry-level job seekers
C) Experienced professionals updating their resume
D) All of the above (general public)
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Question 2
How should the application be deployed / run?

A) Locally on the user's machine (run via Python command, open in browser)
B) Hosted on a web server (e.g., deployed to a cloud service)
C) Both options should be supported
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 3
For the PDF resume download feature, which approach do you prefer?

A) Generate PDF on the backend using a Python library (e.g., ReportLab or WeasyPrint)
B) Use the browser's built-in print-to-PDF functionality (simpler, no extra library)
C) Either approach is fine — choose the simplest beginner-friendly option
D) Other (please describe after [Answer]: tag below)

[Answer]: c

---

## Question 4
Should users be able to save and edit their data after initial submission?

A) Yes — users should be able to log back in and update their information
B) No — one-time entry only; the form is filled and the resume/portfolio is generated
C) Basic editing — allow re-submitting the form to overwrite previous data (no login needed)
D) Other (please describe after [Answer]: tag below)

[Answer]: c

---

## Question 5
How many projects and certifications should the form support per user?

A) Fixed number — exactly 3 projects and 3 certifications
B) Dynamic — user can add/remove rows (up to a reasonable limit, e.g., 5 each)
C) Unlimited — user can keep adding as many as needed
D) Other (please describe after [Answer]: tag below)

[Answer]: a

---

## Question 6
For the portfolio webpage, should it be a separate page or the same page as the resume?

A) Separate page — portfolio is a standalone HTML page distinct from the resume view
B) Same page — resume and portfolio are shown together on one page with sections
C) Tabbed view — one page with tabs to switch between Resume and Portfolio
D) Other (please describe after [Answer]: tag below)

[Answer]: b

---

## Question 7
What color scheme / visual style do you prefer for the generated resume and portfolio?

A) Clean white with blue accents (professional, classic)
B) Light grey with dark text (minimal, modern)
C) White with green accents (fresh, creative)
D) Let the AI choose a simple, clean beginner-friendly palette
E) Other (please describe after [Answer]: tag below)

[Answer]: d

---

## Question 8
Should the application support multiple users (each with their own data), or is it single-user?

A) Single-user — one person uses the app at a time, no accounts needed
B) Multi-user — each user has their own profile stored separately in the database
C) Other (please describe after [Answer]: tag below)

[Answer]: a

---

## Question 9: Security Extension
Should security extension rules be enforced for this project?

A) Yes — enforce all SECURITY rules as blocking constraints (recommended for production-grade applications)
B) No — skip all SECURITY rules (suitable for PoCs, prototypes, and experimental projects)
C) Other (please describe after [Answer]: tag below)

[Answer]: b

---

## Question 10: Property-Based Testing Extension
Should property-based testing (PBT) rules be enforced for this project?

A) Yes — enforce all PBT rules as blocking constraints (recommended for projects with business logic, data transformations, serialization, or stateful components)
B) Partial — enforce PBT rules only for pure functions and serialization round-trips
C) No — skip all PBT rules (suitable for simple CRUD applications or beginner projects)
D) Other (please describe after [Answer]: tag below)

[Answer]: c
