# get_job_logs

## Description
Download logs for a specific workflow job or efficiently get all failed job logs for a workflow run

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name

### Optional Parameters
- `job_id` (number): The unique identifier of the workflow job (required for single job logs)
- `run_id` (number): Workflow run ID (required when using failed_only)
- `failed_only` (boolean): When true, gets logs for all failed jobs in run_id
- `return_content` (boolean): Returns actual log content instead of URLs
- `tail_lines` (number): Number of lines to return from the end of the log (default: 500)

## Parameter Validation
- When `failed_only=true`: `run_id` is required
- When `failed_only=false`: `job_id` is required
- Either `job_id` must be provided for single job logs, or `run_id` with `failed_only=true` for failed job logs

## Return Schema

### Single Job Mode (`job_id` provided)
```json
{
  "job_id": 123456789,
  "logs_url": "https://api.github.com/repos/owner/repo/actions/jobs/123456789/logs",
  "message": "Job logs are available for download",
  "note": "The logs_url provides a download link for the individual job logs in plain text format. Use return_content=true to get the actual log content."
}
```

### Single Job Mode with Content (`return_content=true`)
```json
{
  "job_id": 123456789,
  "logs_content": "actual log content...",
  "message": "Job logs content retrieved successfully",
  "original_length": 1500
}
```

### Failed Jobs Mode (`failed_only=true`)
```json
{
  "message": "Retrieved logs for 2 failed jobs",
  "run_id": 1234567890,
  "total_jobs": 5,
  "failed_jobs": 2,
  "logs": [
    {
      "job_id": 123456789,
      "job_name": "test-job",
      "logs_url": "...",
      "message": "Job logs are available for download"
    },
    {
      "job_id": 123456790,
      "job_name": "build-job",
      "logs_content": "error content...",
      "message": "Job logs content retrieved successfully",
      "original_length": 800
    }
  ],
  "return_format": {
    "content": true,
    "urls": false
  }
}
```

### No Failed Jobs Found
```json
{
  "message": "No failed jobs found in this workflow run",
  "run_id": 1234567890,
  "total_jobs": 3,
  "failed_jobs": 0
}
```

## Example Usage

### Get logs for a specific job (URL only)
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "job_id": 123456789
}
```

### Get logs content for a specific job
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "job_id": 123456789,
  "return_content": true,
  "tail_lines": 1000
}
```

### Get logs for all failed jobs in a workflow run
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 1234567890,
  "failed_only": true,
  "return_content": true
}
```

## Implementation Notes
- **Efficient failed job debugging**: Use `failed_only=true` with `run_id` to get logs only for failed jobs
- **Content vs URLs**: Set `return_content=true` to get actual log content, otherwise returns download URLs
- **Log tailing**: `tail_lines` parameter controls how many lines from the end of logs to return (default: 500)
- **Graceful error handling**: If some job logs fail to retrieve in failed_only mode, continues with other jobs
- **Performance optimization**: More efficient than downloading full workflow logs when debugging specific failures
- **Temporary URLs**: Download URLs are temporary and expire after a short time
- Log content is processed through a ring buffer for memory efficiency
