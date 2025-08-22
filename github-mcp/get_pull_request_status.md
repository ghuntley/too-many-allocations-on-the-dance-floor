# get_pull_request_status

Get the status of a specific pull request.

## Annotations
- **Title**: Get pull request status checks
- **Read Only**: true

## Input Schema

```json
{
  "type": "object",
  "properties": {
    "owner": {
      "type": "string",
      "description": "Repository owner"
    },
    "repo": {
      "type": "string",
      "description": "Repository name"
    },
    "pullNumber": {
      "type": "number",
      "description": "Pull request number"
    }
  },
  "required": ["owner", "repo", "pullNumber"]
}
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| owner | string | Yes | Repository owner |
| repo | string | Yes | Repository name |
| pullNumber | number | Yes | Pull request number |

## Example Usage

```json
{
  "tool": "get_pull_request_status",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "pullNumber": 1
  }
}
```

## Return Schema

Returns a status object containing information about the pull request's status checks, including:
- **state**: Overall status state (pending, success, failure, error)
- **total_count**: Total number of status checks
- **sha**: The commit SHA being checked
- **statuses**: Array of individual status check objects
- **check_runs**: Array of check run objects (if using GitHub Checks API)

### Status Object Structure
```json
{
  "state": "success",
  "total_count": 3,
  "sha": "6dcb09b5b57875f334f61aebed695e2e4193db5e",
  "statuses": [
    {
      "id": 1,
      "state": "success",
      "description": "Build finished successfully",
      "target_url": "https://ci.example.com/build/123",
      "context": "continuous-integration/jenkins",
      "created_at": "2024-01-01T10:00:00Z",
      "updated_at": "2024-01-01T10:05:00Z"
    },
    {
      "id": 2,
      "state": "success", 
      "description": "All tests passed",
      "target_url": "https://ci.example.com/test/123",
      "context": "continuous-integration/test",
      "created_at": "2024-01-01T10:01:00Z",
      "updated_at": "2024-01-01T10:03:00Z"
    }
  ],
  "check_runs": [
    {
      "id": 4,
      "name": "Security Scan",
      "status": "completed",
      "conclusion": "success",
      "started_at": "2024-01-01T10:00:00Z",
      "completed_at": "2024-01-01T10:02:00Z",
      "output": {
        "title": "Security scan completed",
        "summary": "No security issues found"
      }
    }
  ]
}
```

### Status States
- **pending**: Status check is still running
- **success**: Status check passed successfully
- **failure**: Status check failed
- **error**: Status check encountered an error

### Individual Status Properties
- **id**: Unique identifier for the status
- **state**: The state of this status (pending, success, failure, error)
- **description**: Human-readable description of the status
- **target_url**: URL with more details about the status
- **context**: Unique identifier for the status check (e.g., CI system name)
- **created_at**: When the status was created
- **updated_at**: When the status was last updated

### Check Run Properties (GitHub Checks API)
- **id**: Unique identifier for the check run
- **name**: Name of the check
- **status**: Status of the check (queued, in_progress, completed)
- **conclusion**: Conclusion of completed check (success, failure, neutral, cancelled, timed_out, action_required)
- **started_at**: When the check started
- **completed_at**: When the check completed
- **output**: Additional output from the check

## Tool Implementation

This tool uses the GitHub REST API to get the combined status for a pull request's head commit, typically using the `GET /repos/{owner}/{repo}/commits/{ref}/status` endpoint combined with check runs information.
