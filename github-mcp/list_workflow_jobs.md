# list_workflow_jobs

## Description
List jobs for a specific workflow run

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name
- `run_id` (number): The unique identifier of the workflow run

### Optional Parameters
- `filter` (enum): Filters jobs by their completed_at timestamp
  - Allowed values: `latest`, `all`
- `page` (number): Page number for pagination (min 1)
- `perPage` (number): Results per page for pagination (min 1, max 100)

## Return Schema
Returns a JSON response containing:
- `jobs`: Array of job objects with details like job ID, name, status, conclusion, steps, etc.
- `optimization_tip` (string): Suggestion for debugging failed jobs efficiently

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 1234567890,
  "filter": "latest",
  "page": 1,
  "perPage": 30
}
```

## Example Response Structure
```json
{
  "jobs": {
    "total_count": 2,
    "jobs": [
      {
        "id": 123456789,
        "run_id": 1234567890,
        "name": "build",
        "status": "completed",
        "conclusion": "success",
        "started_at": "2023-01-01T12:00:00Z",
        "completed_at": "2023-01-01T12:05:00Z",
        "steps": [...],
        "url": "...",
        "html_url": "...",
        "logs_url": "..."
      }
    ]
  },
  "optimization_tip": "For debugging failed jobs, consider using get_job_logs with failed_only=true and run_id=1234567890 to get logs directly without needing to list jobs first"
}
```

## Implementation Notes
- Uses GitHub Actions API to list workflow jobs
- Supports filtering by completion status (`latest` vs `all`)
- Supports standard pagination parameters
- Provides optimization tip for efficient failed job debugging
- Each job includes comprehensive details including steps, timing, and URLs
