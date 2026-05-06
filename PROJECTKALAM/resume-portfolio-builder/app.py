"""
app.py — Resume + Portfolio Builder
-------------------------------------
Flask application entry point.

Responsibilities:
  - Initialize the SQLite database on startup
  - Serve the input form (GET /)
  - Process form submissions (POST /save)
  - Render the resume + portfolio view (GET /view)

Routes:
  GET  /       → Show input form (pre-populated if profile exists)
  POST /save   → Save or update profile, redirect to /view
  GET  /view   → Show resume + portfolio page

Usage:
  python app.py
  Then open http://localhost:5000 in your browser.
"""

from flask import Flask, render_template, request, redirect, url_for
from database import init_db, get_data, save_data, update_data

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------

app = Flask(__name__)


# ---------------------------------------------------------------------------
# Route: Home — Input Form
# ---------------------------------------------------------------------------

@app.route("/", methods=["GET"])
def index():
    """
    Render the profile input form.

    On first visit, profile is None and the form is empty.
    On return visits, profile is pre-populated with stored data
    so the user can review and edit their information.

    Returns:
        Rendered index.html template with profile context.
    """
    profile = get_data()          # None on first visit, dict on return
    return render_template("index.html", profile=profile)


# ---------------------------------------------------------------------------
# Route: Save — Process Form Submission
# ---------------------------------------------------------------------------

@app.route("/save", methods=["POST"])
def save():
    """
    Process the submitted profile form.

    Extracts all fields from the POST request, strips whitespace,
    then decides whether to INSERT (first time) or UPDATE (edit).

    Business rules enforced here:
      - BR-01: Required fields stripped of whitespace
      - BR-04: Save vs. update decision based on existing data
      - BR-09: POST-Redirect-GET — always redirect to /view after save

    Returns:
        Redirect to GET /view after successful save/update.
    """
    # --- Extract all form fields (strip whitespace from each) ---
    data = {
        # Personal information
        "name":           request.form.get("name", "").strip(),
        "email":          request.form.get("email", "").strip(),
        "phone":          request.form.get("phone", "").strip(),
        "github_url":     request.form.get("github_url", "").strip(),
        "linkedin_url":   request.form.get("linkedin_url", "").strip(),

        # Education and skills
        "education":      request.form.get("education", "").strip(),
        "skills":         request.form.get("skills", "").strip(),

        # Project 1
        "project1_title": request.form.get("project1_title", "").strip(),
        "project1_desc":  request.form.get("project1_desc", "").strip(),
        "project1_url":   request.form.get("project1_url", "").strip(),

        # Project 2
        "project2_title": request.form.get("project2_title", "").strip(),
        "project2_desc":  request.form.get("project2_desc", "").strip(),
        "project2_url":   request.form.get("project2_url", "").strip(),

        # Project 3
        "project3_title": request.form.get("project3_title", "").strip(),
        "project3_desc":  request.form.get("project3_desc", "").strip(),
        "project3_url":   request.form.get("project3_url", "").strip(),

        # Certification 1
        "cert1_name":     request.form.get("cert1_name", "").strip(),
        "cert1_org":      request.form.get("cert1_org", "").strip(),
        "cert1_year":     request.form.get("cert1_year", "").strip(),

        # Certification 2
        "cert2_name":     request.form.get("cert2_name", "").strip(),
        "cert2_org":      request.form.get("cert2_org", "").strip(),
        "cert2_year":     request.form.get("cert2_year", "").strip(),

        # Certification 3
        "cert3_name":     request.form.get("cert3_name", "").strip(),
        "cert3_org":      request.form.get("cert3_org", "").strip(),
        "cert3_year":     request.form.get("cert3_year", "").strip(),
    }

    # --- BR-04: Decide INSERT vs UPDATE ---
    existing = get_data()
    if existing:
        update_data(data)   # Profile exists — overwrite all fields
    else:
        save_data(data)     # First submission — insert new row

    # --- BR-09: POST-Redirect-GET — prevent duplicate submissions on refresh ---
    return redirect(url_for("view"))


# ---------------------------------------------------------------------------
# Route: View — Resume + Portfolio Page
# ---------------------------------------------------------------------------

@app.route("/view", methods=["GET"])
def view():
    """
    Render the resume and portfolio view page.

    Business rules enforced here:
      - BR-10: If no profile exists yet, redirect to the form.

    Returns:
        Rendered view.html template with profile context,
        or redirect to / if no data has been saved yet.
    """
    profile = get_data()

    # BR-10: Guard — send user back to form if no data exists yet
    if profile is None:
        return redirect(url_for("index"))

    return render_template("view.html", profile=profile)


# ---------------------------------------------------------------------------
# Application entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # Initialize the database (creates table if it doesn't exist)
    # This is safe to call on every startup — uses IF NOT EXISTS
    init_db()

    # Start the Flask development server
    # debug=True enables auto-reload on code changes (useful during development)
    print("Starting Resume + Portfolio Builder...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True)
