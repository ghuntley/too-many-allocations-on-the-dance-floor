# get_tag

Get details about a specific git tag in a GitHub repository.

## Description

This tool retrieves detailed information about a specific git tag, including the tag object and associated commit information.

## Tool Schema

```json
{
  "name": "get_tag",
  "description": "Get details about a specific git tag in a GitHub repository",
  "annotations": {
    "title": "Get tag details",
    "readOnlyHint": true
  },
  "inputSchema": {
    "type": "object",
    "required": [
      "owner",
      "repo",
      "tag"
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
      "tag": {
        "type": "string",
        "description": "Tag name"
      }
    }
  }
}
```

## Parameters

### Required
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **tag** (string): Tag name

## Example Usage

```json
{
  "name": "get_tag",
  "arguments": {
    "owner": "sourcegraph",
    "repo": "sourcegraph",
    "tag": "v5.2.0"
  }
}
```

## Return Schema

Returns detailed tag object information:

```json
{
  "sha": "string",
  "url": "string",
  "tagger": {
    "name": "string",
    "email": "string",
    "date": "string"
  },
  "object": {
    "sha": "string",
    "type": "string",
    "url": "string"
  },
  "tag": "string",
  "message": "string",
  "node_id": "string"
}
```

## Implementation Notes

- First retrieves the tag reference using `GET /repos/{owner}/{repo}/git/refs/tags/{tag}`
- Then fetches the tag object using `GET /repos/{owner}/{repo}/git/tags/{sha}`
- Read-only operation (readOnlyHint: true)
- Returns raw GitHub API response as JSON string
- Handles both lightweight and annotated tags
