# get_workflow_run

## Description
Get details of a specific workflow run

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name
- `run_id` (number): The unique identifier of the workflow run

## Return Schema
Returns a JSON response containing detailed information about the specified workflow run. The response structure follows GitHub's API format for a single workflow run, including:
- Run ID, status, conclusion
- Workflow information
- Timing details (created_at, updated_at, run_started_at)
- Actor information
- Event details
- Branch/commit information
- Jobs URL and other related URLs

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 1234567890
}
```

## Implementation Notes
- Uses GitHub Actions API endpoint to get workflow run by ID
- Returns comprehensive workflow run details
- Useful for getting status and metadata about a specific run
- Response is automatically marshaled to JSON format
