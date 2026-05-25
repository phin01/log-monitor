# Visual Improvements Plan - Log Monitor Dashboard

## Context
The project has been refactored and is fully functional, pulling data from PostgreSQL via ORM queries and displaying it on the dashboard. However, the UI/UX is described as "painfully ugly" and not useful. This plan consolidates all visual requirements from the specs to guide a comprehensive redesign of the HTML, CSS, and JavaScript components.

---

## Files to Modify/Create

### Core Files
- `templates/base.html` - Base layout structure
- `templates/dashboard.html` - Main dashboard page with project status bars
- `static/css/dashboard.css` - All styling (NEW)
- `static/js/dashboard.js` - Auto-refresh logic (NEW)

---

## Visual Requirements Summary

### 1. HTML Structure (`templates/base.html`, `templates/dashboard.html`)

#### Base Template Layout
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Log Monitor{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/dashboard.css') }}">
</head>
<body>
    <header>
        <h1>{% block header_title %}Log Monitor Dashboard{% endblock %}</h1>
    </header>
    
    <main>
        {% block content %}{% endblock %}
    </main>
    
    <script src="{{ url_for('static', filename='js/dashboard.js') }}"></script>
</body>
</html>
```

#### Dashboard Page Structure (`templates/dashboard.html`)
- Extends `base.html` with title "Log Monitor Dashboard"
- Header section containing:
  - App name heading
  - Manual refresh button ("Refresh Dashboard")
- Main container for project status bars (populated from Flask route)
- Each project row contains:
  - Project name label
  - Color-coded status bar (green/orange/red based on failure ratio)
  - Hover tooltip area showing individual log entries

### 2. CSS Styling (`static/css/dashboard.css`)

#### Required Sections

**Base Styles**
- Reset browser defaults
- System font family
- Body: margin reset, background color (#f5f5f5), text color (#333)

**Color Variables (:root)**
```css
--color-success: #28a745;   /* Green */
--color-warning: #ffc107;   /* Orange/Yellow */
--color-danger: #dc3545;    /* Red */
--color-bg: #f5f5f5;        /* Light gray background */
--color-text: #333;         /* Dark text */
```

**Layout Styles**
- Header: centered title, padding
- Main container: max-width, centering
- Project grid: CSS Grid or Flexbox layout
- Responsive breakpoints for mobile (768px tablet breakpoint)
- Stack layout on small screens

**Status Bar Styles**
- Container styling for each project row
- Individual status bar segments with green/orange/red colors
- Height and width specifications
- Border-radius for rounded corners
- Hover effects on status bars

**Tooltip Styles**
- Hidden by default (position: absolute/relative)
- Visible on hover with transition effect
- Background color and padding
- Arrow styling for tooltip

**Responsive Design**
- Mobile-first approach
- Breakpoint at 768px for tablet adjustments
- Stack layout on small screens (< 768px)

### 3. JavaScript Auto-refresh (`static/js/dashboard.js`)

#### Required Functions

**Configuration**
```javascript
const REFRESH_INTERVAL = 900000; // 15 minutes in milliseconds
```

**Auto-refresh Function**
```javascript
function startAutoRefresh() {
    setInterval(() => {
        window.location.reload();
    }, REFRESH_INTERVAL);
}
// Start on page load
startAutoRefresh();
```

**Manual Refresh Handler**
```javascript
function manualRefresh() {
    window.location.reload();
}
```

**Error Handling**
- Try-catch around auto-refresh to handle network errors
- Log errors to console (visible in browser DevTools)
- Continue attempting refresh even if error occurs

---

## Color Logic Reference

| Failure Ratio | Color | CSS Class | Description |
|---------------|-------|-----------|-------------|
| 0.0 (0%) | Green | `.status-success` | All logs in hour were successful |
| > 0.0 and < 1.0 | Orange | `.status-warning` | Some failures, but not all |
| 1.0 (100%) | Red | `.status-danger` | All logs in hour failed |

---

## Acceptance Criteria

### HTML/Templates
- [ ] `templates/base.html` provides consistent layout with blocks for content/header/title
- [ ] `templates/dashboard.html` extends base template and displays dashboard content
- [ ] Manual refresh button is visible and functional in header area
- [ ] Project status bars are properly structured with hover tooltip areas

### CSS Styling
- [ ] `static/css/dashboard.css` exists with all required styles
- [ ] Status bars display green (0% failures), orange (some failures), red (all failures)
- [ ] Projects laid out in responsive grid or column structure
- [ ] Hover effects on status bars show tooltip with individual log entries
- [ ] Design is responsive and works on mobile, tablet, and desktop screens
- [ ] No external CSS dependencies used

### JavaScript
- [ ] Manual refresh button reloads page immediately when clicked
- [ ] Auto-refresh triggers every 15 minutes (900 seconds)
- [ ] Auto-refresh starts automatically on page load
- [ ] Errors during auto-refresh are logged but don't break functionality
- [ ] JavaScript is embedded in `templates/dashboard.html` or loaded from static/js/

---

## Implementation Order

1. **CSS First** - Create `static/css/dashboard.css` with all styles (color variables, layout, status bars, tooltips, responsive design)
2. **HTML Structure** - Update `templates/base.html` and `templates/dashboard.html` to use the new structure
3. **JavaScript** - Create `static/js/dashboard.js` with auto-refresh logic
4. **Integration Testing** - Run the app and verify all visual elements render correctly

---

## Verification Steps

1. Start the Flask app: `python run.py`
2. Open browser to `http://localhost:5000/dashboard`
3. Verify manual refresh button appears in header
4. Check status bar colors match expected failure ratios (hover over bars)
5. Test responsive design by resizing browser window
6. Verify auto-refresh works (check console for any errors, then wait 15 minutes or manually test reload)
