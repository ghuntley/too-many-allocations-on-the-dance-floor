# list_workflows

## Description
List workflows in a repository

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name

### Optional Parameters
- `page` (number): Page number for pagination (min 1)
- `perPage` (number): Results per page for pagination (min 1, max 100)

## Return Schema
Returns a JSON response containing the workflows in the repository. The response structure follows GitHub's API format for workflows.

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "page": 1,
  "perPage": 30
}
```

## Implementation Notes
- Uses GitHub Actions API endpoint to list workflows
- Supports standard pagination parameters
- Returns all workflows available in the specified repository
- Response is automatically marshaled to JSON format
