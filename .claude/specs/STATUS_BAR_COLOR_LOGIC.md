# Status Bar Color Logic Specification

## Overview
Define the color-coding rules for status bars based on failure ratios.

---

## Failure Ratio Calculation

```python
failure_ratio = failure_count / total_logs
```

Where:
- `total_logs` = success_count + failure_count
- If `total_logs == 0`, use ratio of 0 (no data)

---

## Color Mapping Rules

| Failure Ratio | Color | CSS Class | Description |
|---------------|-------|-----------|-------------|
| 0.0 (0%) | Green | `.status-success` | All logs in hour were successful |
| > 0.0 and < 1.0 | Orange | `.status-warning` | Some failures, but not all |
| 1.0 (100%) | Red | `.status-danger` | All logs in hour failed |

---

## Implementation Logic

```python
def get_status_color(failure_count, total_logs):
    if total_logs == 0:
        return 'success'  # No data = neutral green
    
    failure_ratio = failure_count / total_logs
    
    if failure_ratio >= 1.0:
        return 'danger'   # All failed
    elif failure_ratio > 0.0:
        return 'warning'  # Some failures
    else:
        return 'success'  # No failures
```

---

## Acceptance Criteria

1. Green status bar when failure_count == 0 (or total_logs == 0)
2. Orange status bar when 0 < failure_ratio < 1.0
3. Red status bar when failure_ratio >= 1.0
4. Color is determined by calculating: failure_count / total_logs
