---
title: Project Information
tags:
  - screen
  - customer-portal
  - project
  - content
created: 2026-03-10
updated: 2026-03-10
---

# Project Information

**Route**: `/project`
**Screenshots**: `screenshots/customer-portal/project.png`, `screenshots/customer-portal/project-scrolled.png`

## Purpose
Provides customers with comprehensive project information including videos, walkthroughs, and floor plan galleries for their registered project.

## Layout

### Header
- Project name: **HoABL Naigaon**
- RERA ID: **P99000080106**

### Hero Section
- Full-width banner image/video
- "See the Vision Come Alive"
- "Explore Project Videos & Walkthrough"

### Video Library
| # | Title | Category | Duration |
|---|-------|----------|----------|
| 1 | Location - Epicentre of Growth | Location | 06:45 |
| 2 | Your Future Growth Home -- Development Walkthrough | Project Walkthrough | 03:39 |
| 3 | Integrated Project Planning for 1 BHK | Science Behind Every Detail | 03:26 |
| 4 | Integrated Project Planning for 2 BHK | Science Behind Every Detail | 04:28 |
| 5 | Connectivity and Accessibility | Connectivity | 04:31 |
| 6 | How to Apply for a Home Loan -- Step by Step (English) | User Guide | 03:07 |

Each video card shows:
- Thumbnail image
- Duration badge
- Category label
- Title

### Gallery
- Floor plan images with "Preview" overlay on hover
- Observed plans: Typical Floor Plan, 1 BHK Growth Home, 2 BHK Growth Home, 1 BHK Rise Home
- Each image can be previewed in a lightbox

## Content Management
Per requirements, project content (public-facing messaging, creatives) is managed through **Strapi CMS**, which acts as the business content and configuration layer separate from core application code.
