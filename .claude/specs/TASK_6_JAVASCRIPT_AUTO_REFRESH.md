# Task 6: JavaScript Auto-refresh Specification

## Overview
Implement JavaScript for automatic page refresh and manual refresh functionality.

---

## Files to Create/Modify

### `templates/dashboard.html` (MODIFY)
Add embedded JavaScript section with auto-refresh logic.

---

## Required Implementation

### 1. Manual Refresh Button
- HTML button element in header area
- Text: "Refresh Dashboard" or similar
- Click handler calls refresh function

### 2. Auto-refresh Function
```javascript
// Configuration
const REFRESH_INTERVAL = 900000; // 15 minutes in milliseconds

function startAutoRefresh() {
    // Reload page every 15 minutes
    setInterval(() => {
        window.location.reload();
    }, REFRESH_INTERVAL);
}

// Start on page load
startAutoRefresh();
```

### 3. Manual Refresh Handler
```javascript
function manualRefresh() {
    window.location.reload();
}
```

### 4. Error Handling
- Try-catch around auto-refresh to handle network errors
- Log errors to console (visible in browser DevTools)
- Continue attempting refresh even if error occurs

---

## Acceptance Criteria

1. Manual refresh button is visible and functional in dashboard header
2. Clicking refresh button reloads the page immediately
3. Auto-refresh triggers every 15 minutes (900 seconds / 900,000 ms)
4. Auto-refresh starts automatically on page load
5. Errors during auto-refresh are logged but don't break functionality
6. JavaScript is embedded in `templates/dashboard.html`
