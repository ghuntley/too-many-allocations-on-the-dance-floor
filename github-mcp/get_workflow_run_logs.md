# get_workflow_run_logs

## Description
Download logs for a specific workflow run (EXPENSIVE: downloads ALL logs as ZIP. Consider using get_job_logs with failed_only=true for debugging failed jobs)

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name
- `run_id` (number): The unique identifier of the workflow run

## Return Schema
Returns a JSON response containing:
- `logs_url` (string): Download URL for the complete workflow run logs as a ZIP archive
- `message` (string): Status message
- `note` (string): Information about the logs format
- `warning` (string): Warning about the expensive nature of this operation
- `optimization_tip` (string): Suggestion to use get_job_logs for failed job debugging

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 1234567890
}
```

## Example Response
```json
{
  "logs_url": "https://api.github.com/repos/octocat/hello-world/actions/runs/1234567890/logs",
  "message": "Workflow run logs are available for download",
  "note": "The logs_url provides a download link for the complete workflow run logs as a ZIP archive. You can download this archive to extract and examine individual job logs.",
  "warning": "This downloads ALL logs as a ZIP file which can be large and expensive. For debugging failed jobs, consider using get_job_logs with failed_only=true and run_id instead.",
  "optimization_tip": "Use: get_job_logs with parameters {run_id: 1234567890, failed_only: true} for more efficient failed job debugging"
}
```

## Implementation Notes
- **EXPENSIVE OPERATION**: Downloads all logs for all jobs in the workflow run
- Logs are provided as a ZIP archive containing all job logs
- For debugging purposes, consider using `get_job_logs` with `failed_only=true` instead
- The download URL is temporary and expires after a short time
- More efficient alternative: Use get_job_logs for targeted log retrieval
