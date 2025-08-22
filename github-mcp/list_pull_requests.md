# list_pull_requests

List pull requests in a GitHub repository. If the user specifies an author, then DO NOT use this tool and use the search_pull_requests tool instead.

## Annotations
- **Title**: List pull requests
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
    "state": {
      "type": "string",
      "description": "Filter by state",
      "enum": ["open", "closed", "all"]
    },
    "head": {
      "type": "string",
      "description": "Filter by head user/org and branch"
    },
    "base": {
      "type": "string",
      "description": "Filter by base branch"
    },
    "sort": {
      "type": "string",
      "description": "Sort by",
      "enum": ["created", "updated", "popularity", "long-running"]
    },
    "direction": {
      "type": "string",
      "description": "Sort direction",
      "enum": ["asc", "desc"]
    },
    "page": {
      "type": "number",
      "description": "Page number for pagination (min 1)",
      "minimum": 1
    },
    "perPage": {
      "type": "number",
      "description": "Results per page for pagination (min 1, max 100)",
      "minimum": 1,
      "maximum": 100
    }
  },
  "required": ["owner", "repo"]
}
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| owner | string | Yes | Repository owner |
| repo | string | Yes | Repository name |
| state | string | No | Filter by state (open, closed, all) |
| head | string | No | Filter by head user/org and branch |
| base | string | No | Filter by base branch |
| sort | string | No | Sort by (created, updated, popularity, long-running) |
| direction | string | No | Sort direction (asc, desc) |
| page | number | No | Page number for pagination (min 1) |
| perPage | number | No | Results per page for pagination (min 1, max 100) |

## Example Usage

### Basic listing
```json
{
  "tool": "list_pull_requests",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World"
  }
}
```

### Filter by state and sort
```json
{
  "tool": "list_pull_requests",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "state": "open",
    "sort": "updated",
    "direction": "desc"
  }
}
```

### With pagination
```json
{
  "tool": "list_pull_requests",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "state": "all",
    "page": 2,
    "perPage": 50
  }
}
```

## Return Schema

Returns an array of pull request objects, each containing:
- Pull request metadata (number, title, state, etc.)
- Author information
- Base and head branch details
- Creation and update timestamps
- Labels and assignees (if any)

The response follows GitHub's REST API pull request list structure.

## Tool Implementation

This tool uses the GitHub REST API `GET /repos/{owner}/{repo}/pulls` endpoint to list pull requests with optional filtering and pagination parameters.

## Important Note

If the user specifies an author filter, use the `search_pull_requests` tool instead of this one, as this tool doesn't support author filtering.
