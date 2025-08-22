# list_releases

List releases in a GitHub repository.

## Description

This tool lists all releases in a GitHub repository with optional pagination support.

## Tool Schema

```json
{
  "name": "list_releases",
  "description": "List releases in a GitHub repository",
  "annotations": {
    "title": "List releases",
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
  "name": "list_releases",
  "arguments": {
    "owner": "sourcegraph",
    "repo": "sourcegraph",
    "page": 1,
    "perPage": 10
  }
}
```

## Return Schema

Returns a JSON array of release objects. Each release object contains:

```json
[
  {
    "id": 0,
    "node_id": "string",
    "tag_name": "string",
    "name": "string",
    "body": "string",
    "draft": false,
    "prerelease": false,
    "created_at": "string",
    "published_at": "string",
    "author": {
      "login": "string",
      "id": 0,
      "node_id": "string",
      "avatar_url": "string",
      "url": "string"
    },
    "assets": [
      {
        "id": 0,
        "node_id": "string",
        "name": "string",
        "label": "string",
        "content_type": "string",
        "size": 0,
        "download_count": 0,
        "created_at": "string",
        "updated_at": "string",
        "browser_download_url": "string"
      }
    ],
    "tarball_url": "string",
    "zipball_url": "string",
    "html_url": "string",
    "url": "string"
  }
]
```

## Implementation Notes

- Uses GitHub's REST API `GET /repos/{owner}/{repo}/releases`
- Supports GitHub's standard pagination via `page` and `perPage` parameters
- Read-only operation (readOnlyHint: true)
- Returns raw GitHub API response as JSON string
- Results are ordered by creation date (most recent first)
