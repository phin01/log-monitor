# Task 1: Project Setup Specification

## Overview
Initialize the Flask project structure with necessary configuration files, environment templates, and dependency management.

---

## Files to Create/Modify

### 1. `.env.example` (NEW)
Template file for database credentials.

**Content:**
```
DATABASE_URL=postgresql://username:password@localhost:5432/log_monitor_db
```

### 2. `.gitignore` (MODIFY)
Add Flask and Python project-specific entries.

**Additional entries to add:**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
ENV/
.env
*.log
*.swp
.DS_Store

# Flask
instance/
.webassets-cache
```

### 3. `requirements.txt` (MODIFY)
List all Python dependencies for the project.

**Dependencies to add:**
- flask>=2.0.0
- sqlalchemy>=2.0.0
- psycopg2-binary>=2.9.0

---

## Acceptance Criteria

1. `.env.example` file exists with DATABASE_URL placeholder in correct format
2. `.gitignore` includes Python and Flask-specific exclusions (venv, .env, __pycache__, etc.)
3. `requirements.txt` contains all three required dependencies with pinned versions
4. All files are readable and properly formatted
5. No code snippets or implementation details in these spec files
