# Log Monitor Dashboard Implementation Plan (Draft)

## Goal
Implement a dynamic dashboard that displays script execution health over time, matching the design mockup (@target.png). The goal is to calculate and visualize the success ratio ($S/N$) for every unique script within hourly buckets, making the system fully dynamic when new scripts are added.

## 📐 Architecture Overview
The solution will follow a three-layer pattern: Data Access $\rightarrow$ API Route $\rightarrow$ Frontend Presentation.

### Phase 1: Backend - Data Access Layer (`app/services/query_service.py`)
**Function:** `get_hourly_dashboard_metrics(script_names, start_date, end_date)`
*   **Input:** List of scripts (str), Start Date (datetime), End Date (datetime).
*   **Logic:** Must use SQLAlchemy with PostgreSQL dialect features to perform the aggregation. Use `sqlalchemy.func.date_trunc('hour', run.execution_time)` for accurate hourly bucketing.
*   **Aggregation:** Calculate $N$ (Total Runs) and $S$ (Success Count) per combination of (Hour, Script Name).
*   **Output Transformation:** Iterate over raw SQL results to calculate the ratio ($R = S/N$) and determine the final status color:
    *   Green: $R=1.0$
    *   Orange: $0 < R < 1.0$
    *   Red: $R=0.0$
*   **Return Format:** A list of structured dictionaries: `{hour: datetime object, script_name: str, ratio: float, color: 'green'|'orange'|'red'}`.

### Phase 2: Backend - API Endpoint (`app/routes.py`)
**Endpoint:** `GET /api/dashboard/logs`
*   **Functionality:** This route handles incoming requests from the frontend.
*   **Input Handling:** Must parse optional query parameters for `start_date`, `end_date`, and `script_names`. The function must default to fetching data for the **last 7 full days**.
*   **Orchestration:** Calls the new service function in Phase 1, handling potential database errors or empty result sets gracefully.
*   **Output:** Returns a JSON object matching the structure defined in Phase 1's output format.

### Phase 3: Frontend - Visualization (`<dashboard_template>.html` & JS)
*   **Data Fetching:** Client-side JavaScript must fetch data from `/api/dashboard/logs`, managing date input changes to trigger a new API call with updated parameters.
*   **Rendering:** The frontend logic must dynamically generate a card for every unique `script_name` received in the dataset. For each script, it must iterate over all associated hourly records and render a status indicator using CSS classes controlled by the received `color` field (e.g., `<span class="status-green"></span>`).

### Critical Dependencies
1.  **Database:** PostgreSQL is required; connection details from `.env` (`DATABASE_URL`) are mandatory.
2.  **Libraries:** Requires SQLAlchemy and appropriate PostgreSQL dialect extensions for advanced date/time functions.

### Test Strategy
*   **Unit Tests (query\_service):** Mock the database session to ensure the ratio calculation and color logic work correctly across all boundary conditions (100%, 0%, mixed, partial hours).
*   **Integration Tests (routes.py):** Use test containers or mock API responses to validate that the route correctly passes parameters to the service layer and returns valid JSON structure.
*   **E2E Test:** Run the application (`python run.py`) and verify a simulated data write/read cycle completes successfully on the dashboard.