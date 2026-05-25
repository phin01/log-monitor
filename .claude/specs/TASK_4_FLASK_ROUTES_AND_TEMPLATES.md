# Task 4: Flask Routes & Templates Specification

## Overview
Create Flask application with dashboard route and Jinja2 templates.

---

## Files to Create/Modify

### 1. `app/__init__.py` (MODIFY)
Flask app factory with routes and database initialization.

**Required content:**
- Import Flask, SQLAlchemy, config, models from query_service
- Define `create_app()` function that:
  - Creates Flask app instance
  - Configures app.config() using Config class
  - Initializes database (creates tables on startup)
  - Registers blueprints/routes
- Register `/dashboard` route

### 2. `templates/base.html` (NEW)
Base template with layout structure.

**Required structure:**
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

### 3. `templates/dashboard.html` (NEW)
Main dashboard page extending base template.

**Required structure:**
- Extends `base.html` with title block "Log Monitor Dashboard"
- Header section with app name and refresh button
- Container for project status bars
- Each project row contains:
  - Project name label
  - Status bar (color-coded based on failure ratio)
  - Hover tooltip area

### 4. `static/js/dashboard.js` (NEW)
JavaScript for auto-refresh functionality.

**Required functions:**
- Auto-refresh every 15 minutes (900 seconds) by reloading page
- Manual refresh button that triggers reload
- Error handling for network failures

---

## Acceptance Criteria

1. `app/__init__.py` creates Flask app with `/dashboard` route and database initialization
2. `templates/base.html` provides consistent layout structure with blocks for content/header/title
3. `templates/dashboard.html` extends base template and displays dashboard content
4. `static/js/dashboard.js` implements 15-minute auto-refresh polling
5. Manual refresh button is functional as fallback
