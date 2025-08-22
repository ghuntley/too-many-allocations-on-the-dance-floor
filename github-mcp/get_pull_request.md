# get_pull_request

Get details of a specific pull request in a GitHub repository.

## Annotations
- **Title**: Get pull request details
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
  "tool": "get_pull_request",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "pullNumber": 1
  }
}
```

## Return Schema

Returns a JSON object containing the full pull request details, including:
- Pull request metadata (title, body, state, etc.)
- Author information
- Base and head branch details
- Merge status
- Review information
- Labels and assignees
- Creation and update timestamps

The response follows GitHub's REST API pull request object structure.

## Tool Implementation

This tool uses the GitHub REST API `GET /repos/{owner}/{repo}/pulls/{pull_number}` endpoint to retrieve pull request details.
