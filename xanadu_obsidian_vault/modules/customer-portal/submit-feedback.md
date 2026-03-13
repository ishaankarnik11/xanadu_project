---
title: Submit Call Feedback
tags:
  - screen
  - customer-portal
  - feedback
  - assisted-sales
created: 2026-03-10
updated: 2026-03-10
---

# Submit Call Feedback

**Route**: Modal dialog, triggered from "Submit Feedback" button on Home/Registration pages
**Screenshot**: `screenshots/customer-portal/submit-feedback.png`

## Purpose
Structured feedback collection form for customers after assisted sales calls/interactions with Sales Managers. Supports the assisted conversion journey described in requirements.

## Form Fields

| # | Question | Type | Options | Required |
|---|----------|------|---------|----------|
| 1 | Overall satisfaction | Star rating | 1-5 stars | Yes |
| 2 | Was your query resolved? | Radio | Yes / Partially / No | Yes |
| 3 | Call punctuality | Radio | On time / Late / No-show / Rescheduled | Yes |
| 4 | Call quality | Radio | Good / Ok / Poor | Yes |
| 5 | Next steps clarity | Radio | Yes / Somewhat / No | Yes |
| 6 | Interest level | Radio | High / Medium / Low | Yes |
| 7 | Do you need a follow-up call? | Radio | Yes / No | Yes |
| - | Improvement comments | Textarea | Free text (max 1000 chars) | No |

## Actions
- **Cancel** -- close dialog without saving
- **Submit** -- submit feedback

## Relationship to Requirements
This maps to the "Assisted Sales, Site Visits, and Feedback" section in requirements:
- Feedback submission by both SM and customer after calls
- Video-call or assisted call workflows
- The structured questions capture: satisfaction, resolution, punctuality, quality, clarity, interest, and follow-up need
- This is clearly a post-call feedback mechanism, not a general feedback form
