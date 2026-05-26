# Database Schema Reference

## Database name

- sptraffic

## PostgreSQL Schema name

- logging

## Table name

- script_runs

## Source Table Structure

Based on the project description, the source table has:

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Primary key (auto-increment) |
| `script_name` | VARCHAR(255) | Name of the logging source |
| `run_at` | TIMESTAMP | When the log was recorded |
| `succeeded` | BOOLEAN | Whether execution succeeded |
| `error_message` | TEXT | Error details if failed |


