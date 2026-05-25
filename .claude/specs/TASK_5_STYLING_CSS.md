# Task 5: Styling (CSS) Specification

## Overview
Create CSS styles for the dashboard with color-coded status bars and responsive design.

---

## Files to Create/Modify

### `static/css/dashboard.css` (NEW)

**Required sections:**

#### 1. Base Styles
- Reset browser defaults
- Set font family (system fonts preferred)
- Body styling: margin, background color, text color

#### 2. Layout Styles
- Header styles: centered title, padding
- Main container: max-width, centering
- Project grid: CSS Grid or Flexbox layout
- Responsive breakpoints for mobile devices

#### 3. Status Bar Styles
- Container styling for each project row
- Individual status bar segments (green/orange/red)
- Height and width specifications
- Border-radius for rounded corners
- Hover effects on status bars

#### 4. Color Variables
```css
:root {
    --color-success: #28a745;
    --color-warning: #ffc107;
    --color-danger: #dc3545;
    --color-bg: #f5f5f5;
    --color-text: #333;
}
```

#### 5. Tooltip Styles
- Hidden by default (position: absolute/relative)
- Visible on hover with transition effect
- Background color and padding
- Arrow styling for tooltip

#### 6. Responsive Design
- Mobile-first approach
- Breakpoint at 768px for tablet adjustments
- Stack layout on small screens

---

## Acceptance Criteria

1. `static/css/dashboard.css` exists with all required styles
2. Status bars display green (0% failures), orange (some failures), red (all failures)
3. Projects are laid out in a responsive grid or column structure
4. Hover effects on status bars show tooltip with individual log entries
5. Design is responsive and works on mobile, tablet, and desktop screens
6. No external CSS dependencies used
