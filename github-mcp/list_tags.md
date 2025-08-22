# list_tags

List git tags in a GitHub repository.

## Description

This tool lists all git tags in a GitHub repository with optional pagination support.

## Tool Schema

```json
{
  "name": "list_tags",
  "description": "List git tags in a GitHub repository",
  "annotations": {
    "title": "List tags",
    "readOnlyHint": true
  },
  "inputSchema": {
    "type": "object",
    "required": [
      "owner",
      "repo"
    ],
    "properties": {
      "owner": {
        "type": "string",
        "description": "Repository owner"
      },
      "repo": {
        "type": "string",
        "description": "Repository name"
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
    }
  }
}
```

## Parameters

### Required
- **owner** (string): Repository owner
- **repo** (string): Repository name

### Optional
- **page** (number): Page number for pagination (minimum: 1)
- **perPage** (number): Results per page for pagination (minimum: 1, maximum: 100)

## Example Usage

```json
{
  "name": "list_tags",
  "arguments": {
    "owner": "sourcegraph",
    "repo": "sourcegraph",
    "page": 1,
    "perPage": 10
  }
}
```

## Return Schema

Returns a JSON array of tag objects. Each tag object contains:

```json
[
  {
    "name": "string",
    "zipball_url": "string",
    "tarball_url": "string",
    "commit": {
      "sha": "string",
      "url": "string"
    },
    "node_id": "string"
  }
]
```

## Implementation Notes

- Uses GitHub's REST API `GET /repos/{owner}/{repo}/tags`
- Supports GitHub's standard pagination via `page` and `perPage` parameters
- Read-only operation (readOnlyHint: true)
- Returns raw GitHub API response as JSON string
