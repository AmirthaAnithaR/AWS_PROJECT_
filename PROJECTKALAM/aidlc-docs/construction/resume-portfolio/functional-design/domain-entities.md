# Domain Entities
# Resume + Portfolio Builder

---

## Entity: Profile

The single domain entity in this application. Represents one user's complete resume and portfolio data.

### Attributes

| Attribute | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| `id` | Integer | Yes | Always = 1 | Single-user app; only one profile exists |
| `name` | String | Yes | Non-empty | Full name |
| `email` | String | Yes | Non-empty, valid email format | Contact email |
| `phone` | String | Yes | Non-empty | Phone number (any format) |
| `github_url` | String | No | Valid URL or NULL | GitHub profile link |
| `linkedin_url` | String | No | Valid URL or NULL | LinkedIn profile link |
| `education` | String | No | Free text | Institution, degree, year |
| `skills` | String | No | Free text | Comma or newline separated |
| `project1_title` | String | No | Free text | Title of project 1 |
| `project1_desc` | String | No | Free text | Description of project 1 |
| `project1_url` | String | No | Valid URL or NULL | Link to project 1 |
| `project2_title` | String | No | Free text | Title of project 2 |
| `project2_desc` | String | No | Free text | Description of project 2 |
| `project2_url` | String | No | Valid URL or NULL | Link to project 2 |
| `project3_title` | String | No | Free text | Title of project 3 |
| `project3_desc` | String | No | Free text | Description of project 3 |
| `project3_url` | String | No | Valid URL or NULL | Link to project 3 |
| `cert1_name` | String | No | Free text | Certification 1 name |
| `cert1_org` | String | No | Free text | Issuing organization |
| `cert1_year` | String | No | Free text | Year obtained |
| `cert2_name` | String | No | Free text | Certification 2 name |
| `cert2_org` | String | No | Free text | Issuing organization |
| `cert2_year` | String | No | Free text | Year obtained |
| `cert3_name` | String | No | Free text | Certification 3 name |
| `cert3_org` | String | No | Free text | Issuing organization |
| `cert3_year` | String | No | Free text | Year obtained |

### State

The Profile entity has two states:

```
[Not Exists] ---(first form submit)---> [Exists]
[Exists]     ---(re-submit form)------> [Exists]  (data overwritten)
```

There is no delete state — the single-user app always overwrites.

### Derived Views

From the single Profile entity, two views are derived at render time:

| View | Sections Used | Template |
|---|---|---|
| Resume | All fields | `view.html` (resume section) |
| Portfolio | All fields (different layout) | `view.html` (portfolio section) |

Both views are generated from the same stored data — no separate portfolio entity.
