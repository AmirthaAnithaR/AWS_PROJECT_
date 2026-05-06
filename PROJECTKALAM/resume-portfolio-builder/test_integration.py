"""
test_integration.py — Integration tests for Resume + Portfolio Builder
-----------------------------------------------------------------------
Run with: pytest test_integration.py -v

Tests exercise complete user workflows end-to-end:
  - Form → submit → view (first-time user)
  - Submit → edit → re-submit (update flow)
  - Optional fields absent then added
  - View guard with no data
"""

import pytest
from database import init_db, get_data
import app as flask_app


# ---------------------------------------------------------------------------
# Full profile fixture data
# ---------------------------------------------------------------------------

FULL_PROFILE = {
    "name": "Ayesha Khan",
    "email": "ayesha@email.com",
    "phone": "+92-300-1234567",
    "github_url": "https://github.com/ayeshakhan",
    "linkedin_url": "https://linkedin.com/in/ayeshakhan",
    "education": "BS CS, FAST-NUCES, 2024",
    "skills": "Python, HTML, CSS",
    "project1_title": "Student Portal",
    "project1_desc": "A web app for managing student records",
    "project1_url": "",
    "project2_title": "",
    "project2_desc": "",
    "project2_url": "",
    "project3_title": "",
    "project3_desc": "",
    "project3_url": "",
    "cert1_name": "Python for Everybody",
    "cert1_org": "Coursera",
    "cert1_year": "2023",
    "cert2_name": "",
    "cert2_org": "",
    "cert2_year": "",
    "cert3_name": "",
    "cert3_org": "",
    "cert3_year": "",
}


# ---------------------------------------------------------------------------
# Fixture: isolated test client
# ---------------------------------------------------------------------------

@pytest.fixture
def client(monkeypatch, tmp_path):
    """Flask test client with a fresh isolated database for each test."""
    test_db = str(tmp_path / "integration_test.db")
    monkeypatch.setattr("database.DB_PATH", test_db)
    init_db()
    flask_app.app.config["TESTING"] = True
    with flask_app.app.test_client() as c:
        yield c


# ---------------------------------------------------------------------------
# Integration tests
# ---------------------------------------------------------------------------

def test_full_first_time_user_flow(client):
    """
    Scenario 1: Complete first-time user flow.
    Empty form → fill and submit → view resume + portfolio.
    """
    # Step 1: Home page loads with empty form
    r1 = client.get("/")
    assert r1.status_code == 200
    assert b"profile-form" in r1.data

    # Step 2: Submit form → redirect to /view
    r2 = client.post("/save", data=FULL_PROFILE)
    assert r2.status_code == 302
    assert "/view" in r2.headers["Location"]

    # Step 3: View page shows resume and portfolio
    r3 = client.get("/view")
    assert r3.status_code == 200
    assert b"Ayesha Khan" in r3.data
    assert b"resume-section" in r3.data
    assert b"portfolio-section" in r3.data
    assert b"Student Portal" in r3.data


def test_edit_and_resubmit_flow(client):
    """
    Scenario 2: Edit and re-submit flow.
    Submit → return to form (pre-populated) → change name → resubmit → updated view.
    """
    # Initial submit
    client.post("/save", data=FULL_PROFILE)

    # Form must be pre-populated on return visit
    r_form = client.get("/")
    assert b"Ayesha Khan" in r_form.data

    # Re-submit with updated name
    updated = dict(FULL_PROFILE)
    updated["name"] = "Sara Ahmed"
    client.post("/save", data=updated)

    # View must show updated name
    r_view = client.get("/view")
    assert b"Sara Ahmed" in r_view.data
    assert b"Ayesha Khan" not in r_view.data

    # Database must still have only one row
    profile = get_data()
    assert profile["id"] == 1


def test_optional_fields_absent_then_added(client):
    """
    Scenario 3: Optional GitHub/LinkedIn fields.
    Submit without them → links absent. Add them → links appear.
    """
    # Submit without GitHub/LinkedIn
    no_links = dict(FULL_PROFILE)
    no_links["github_url"] = ""
    no_links["linkedin_url"] = ""
    client.post("/save", data=no_links)

    r1 = client.get("/view")
    assert b"github.com/ayeshakhan" not in r1.data
    assert b"linkedin.com/in/ayeshakhan" not in r1.data

    # Re-submit with GitHub and LinkedIn added
    with_links = dict(FULL_PROFILE)
    with_links["github_url"] = "https://github.com/ayeshakhan"
    with_links["linkedin_url"] = "https://linkedin.com/in/ayeshakhan"
    client.post("/save", data=with_links)

    r2 = client.get("/view")
    assert b"github.com/ayeshakhan" in r2.data
    assert b"linkedin.com/in/ayeshakhan" in r2.data


def test_view_guard_no_data(client):
    """
    Scenario 4: View guard — no data.
    GET /view before any submission must redirect to /.
    """
    r = client.get("/view")
    assert r.status_code == 302
    assert "/" in r.headers["Location"]

    # After redirect, home page must load cleanly
    r2 = client.get("/")
    assert r2.status_code == 200
    assert b"profile-form" in r2.data
