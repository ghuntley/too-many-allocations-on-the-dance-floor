# list_workflow_runs

## Description
List workflow runs for a specific workflow

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name
- `workflow_id` (string): The workflow ID or workflow file name

### Optional Parameters
- `actor` (string): Returns someone's workflow runs. Use the login for the user who created the workflow run
- `branch` (string): Returns workflow runs associated with a branch. Use the name of the branch
- `event` (enum): Returns workflow runs for a specific event type
  - Allowed values: `branch_protection_rule`, `check_run`, `check_suite`, `create`, `delete`, `deployment`, `deployment_status`, `discussion`, `discussion_comment`, `fork`, `gollum`, `issue_comment`, `issues`, `label`, `merge_group`, `milestone`, `page_build`, `public`, `pull_request`, `pull_request_review`, `pull_request_review_comment`, `pull_request_target`, `push`, `registry_package`, `release`, `repository_dispatch`, `schedule`, `status`, `watch`, `workflow_call`, `workflow_dispatch`, `workflow_run`
- `status` (enum): Returns workflow runs with the check run status
  - Allowed values: `queued`, `in_progress`, `completed`, `requested`, `waiting`
- `page` (number): Page number for pagination (min 1)
- `perPage` (number): Results per page for pagination (min 1, max 100)

## Return Schema
Returns a JSON response containing the workflow runs for the specified workflow. The response structure follows GitHub's API format for workflow runs.

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "workflow_id": "main.yml",
  "status": "completed",
  "branch": "main",
  "page": 1,
  "perPage": 30
}
```

## Implementation Notes
- Uses GitHub Actions API endpoint to list workflow runs by filename
- Supports filtering by actor, branch, event type, and status
- Supports standard pagination parameters
- Can accept either workflow ID (numeric) or workflow filename
- Response is automatically marshaled to JSON format
