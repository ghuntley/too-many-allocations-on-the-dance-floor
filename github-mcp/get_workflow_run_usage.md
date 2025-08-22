# get_workflow_run_usage

## Description
Get usage metrics for a workflow run

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name
- `run_id` (number): The unique identifier of the workflow run

## Return Schema
Returns a JSON response containing usage metrics for the specified workflow run. The response structure follows GitHub's API format for workflow run usage, typically including:
- Billable time broken down by operating system (Ubuntu, Windows, macOS)
- Run duration and timing information
- Runner information and costs
- Job-level usage details

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 1234567890
}
```

## Example Response Structure
```json
{
  "billable": {
    "UBUNTU": {
      "total_ms": 180000,
      "jobs": 2,
      "job_runs": [
        {
          "job_id": 123456789,
          "duration_ms": 120000
        },
        {
          "job_id": 123456790,
          "duration_ms": 60000
        }
      ]
    },
    "WINDOWS": {
      "total_ms": 0,
      "jobs": 0,
      "job_runs": []
    },
    "MACOS": {
      "total_ms": 0,
      "jobs": 0,
      "job_runs": []
    }
  },
  "run_duration_ms": 180000
}
```

## Implementation Notes
- Uses GitHub Actions API to get workflow run usage by ID
- Provides billing and usage information for cost analysis
- Breaks down usage by runner operating system
- Includes job-level duration details
- Useful for monitoring workflow costs and performance optimization
- Times are provided in milliseconds
- Only shows billable time (free tier usage may show as 0)
