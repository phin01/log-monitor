const REFRESH_INTERVAL = 900000; // 15 minutes in milliseconds

/**
 * Start auto-refresh of the dashboard every 15 minutes.
 * Handles errors gracefully and continues attempting refresh.
 */
function startAutoRefresh() {
    try {
        setInterval(() => {
            window.location.reload();
        }, REFRESH_INTERVAL);
    } catch (error) {
        console.error('Error starting auto-refresh:', error);
    }
}

/**
 * Manually refresh the dashboard page.
 */
function manualRefresh() {
    window.location.reload();
}

// Start auto-refresh on page load
startAutoRefresh();
