---
title: Unit Selection Grid
tags:
  - screen
  - allocation
  - inventory
  - unit-selection
created: 2026-03-10
updated: 2026-03-10
---

# Unit Selection Grid (Add Unit)

**Route**: `/addunit?rn={registration-number}`
**Screenshot**: `screenshots/allocation-engine/unit-selection.png`

## Purpose
Full-screen interactive inventory grid allowing customers to visually select a unit from available inventory within a specific tower.

## Layout

### Header
- Back arrow + "Add Unit" title
- Confirmation window countdown timer (top-right)

### Registration Context
- "Select Unit for {Registration Number}" (e.g., GHNG-1000008368-F)

### Tower Selector (Left Panel)
Vertical list of towers with availability count:
| Tower | Units Available |
|-------|----------------|
| Crest | 161 |
| Blossom | 3 |

### Inventory Grid (Center)
**Legend**:
| Color | Status |
|-------|--------|
| Green (filled) | Selected |
| White (outline) | Available |
| Red | Sold |
| Orange/Yellow | Paying Now |
| Gray | Refuge (R) |

**Grid Structure**:
- **Rows**: Floors (3 through 35 for Crest tower)
- **Columns**: Unit positions (Unit 1 through Unit 8)

**Unit Column Headers** (for Crest):
| Position | Area (sq.ft.) | Type |
|----------|---------------|------|
| Unit 1 | 323 | 1 BHK Growth |
| Unit 2 | 323 | 1 BHK Growth |
| Unit 3 | 621 | 2 BHK Rise |
| Unit 4 | 485 | 2 BHK Growth |
| Unit 5 | 323 | 1 BHK Growth |
| Unit 6 | 323 | 1 BHK Growth |
| Unit 7 | 485 | 2 BHK Growth |
| Unit 8 | 621 | 2 BHK Rise |

**Special Floor Entries**:
- Certain Unit 4 positions show "REFUGE" instead of a unit number (floors 8, 13, 18, 23, 28, 33)
- These are building refuge areas as per fire safety regulations

### Cell Content
- Each cell shows the unit number (e.g., "3507", "2904")
- Click to select/deselect
- Unavailable units (Sold/Paying Now) are non-interactive

## Observations
- The grid is scrollable vertically to accommodate 30+ floors
- Tower switching reloads the grid with a different floor/unit layout
- Real-time status is critical: "Paying Now" indicates another customer is in checkout
- Crest tower has 161 available units while Blossom has only 3 -- showing different demand levels
