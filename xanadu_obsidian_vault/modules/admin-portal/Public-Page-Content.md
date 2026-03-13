---
title: Public Page Content Control
type: screen
module: Admin Portal
route: /admin/content
status: superseded
created: 2026-03-12
updated: 2026-03-12
---

# Public Page Content Control

> [!WARNING] Superseded
> Public page content is managed through **Strapi CMS** at a separate subdomain (`manage-uat.xrportal.in`). The Admin Portal "CMS" navigation item redirects to the Strapi login page. See [[modules/admin-portal/CMS-Strapi|CMS / Strapi]] for details.

## Route
`/admin/content` (expected — actual is external Strapi at `manage-uat.xrportal.in`)

## Screenshot
> [!WARNING]
> No screenshot available — Admin Portal screens beyond login have not been accessed in the live application.

## Purpose
This screen allows admin users to manage the public-facing content for each project. This includes landing page content, project discovery information, marketing messages, and promotional creatives that appear before a user logs in. The requirements mention a "public project discovery layer" and "public page and message control" as admin capabilities, and Strapi CMS is used as the content management backend.

## Requirements Reference
From `initial_project_overview.md`:
- "public page and message control" -- listed as admin capability
- "A public project discovery layer" that does not require login
- "business content configuration through Strapi"
- "registration closed message", "registration closed creative" -- examples of configurable content
- "public-facing content management", "configurable business messaging"

## Functional Description
1. Admin navigates to Public Page Content from the sidebar
2. Admin selects a project to manage content for
3. Screen presents content blocks that map to the public-facing pages:
   - Project landing page content (description, features, amenities)
   - Marketing banners and creatives
   - Registration status messages (open, closed, waitlist)
   - Promotional pop-ups
4. Admin edits content blocks (likely through Strapi integration or a form interface)
5. Changes are published to the public-facing pages

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Project selector | Dropdown | Choose which project's content to manage |
| Landing page content | Rich text editor / CMS fields | Project description, features, amenities |
| Marketing banner | File upload + text | Promotional banner images and text (observed on login page: "MEGA ALLOTMENT DAY" banner) |
| Registration status message | Text editor | Custom message for registration open/closed/waitlist states |
| Registration creative | File upload | Image/creative shown when registration is closed |
| Pop-up configuration | Form | Configure promotional pop-ups (observed: "6X RESPONSE! Registrations Are Now Closed. Waitlist Open") |
| Publish | Button | Pushes content changes live |
| Preview | Button | Preview changes before publishing |

> [!NOTE] Inferred -- not confirmed in requirements
> The specific UI and content management approach depends on whether the admin portal has its own content editor or relies on Strapi's built-in admin interface. The requirements mention Strapi for business content configuration.

## Business Rules
- Content is project-scoped -- each project has its own public page content
- Registration status messages must reflect actual registration state (open/closed/waitlist)
- Marketing banners appear on login pages and are likely configurable per project
- Strapi is used as the content management layer -- the admin portal may link to Strapi or embed content editing
- Content changes should be previewable before going live

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Content List | Overview of all content blocks for a project | Not yet captured |
| Edit Mode | Editing a specific content block | Not yet captured |
| Preview | Previewing changes before publish | Not yet captured |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Public page and message control | initial_project_overview.md | ❓ Not verified |
| Public project discovery layer | initial_project_overview.md | ❓ Not verified |
| Business content configuration through Strapi | initial_project_overview.md | ❓ Not verified |
| Registration closed message/creative | initial_project_overview.md | ❓ Not verified |
| Configurable business messaging | initial_project_overview.md | ❓ Not verified |

## Related Screens
- [[modules/admin-portal/Project-Setup|Project Setup]] -- project context for content
- [[modules/admin-portal/Registration-Config|Registration Config]] -- registration status affects content display
- [[modules/admin-portal/Message-Management|Message Management]] -- related messaging capability
- [[modules/admin-portal/Strapi-Content-Config|Strapi Content Config]] -- CMS backend for content

## BA Notes
> [!WARNING]
> This screen has NOT been verified in the live application. Documentation is based on requirements from initial_project_overview.md.

> [!QUESTION]
> Is public page content managed through the Admin Portal UI directly, or does it redirect to the Strapi CMS admin panel? The requirements mention both "public page and message control" as an admin capability and "business content configuration through Strapi" — it is unclear whether these are the same or separate interfaces.

> [!NOTE]
> The promotional pop-up observed on the Customer Portal registration page ("6X RESPONSE! Registrations Are Now Closed. Waitlist Open") is likely managed through this screen or via Strapi. See [[UNANSWERED-QUESTIONS]] Q-11 for the related question.
