# get_release_by_tag

Get a specific release by its tag name in a GitHub repository.

## Description

This tool retrieves information about a specific release identified by its tag name.

## Tool Schema

```json
{
  "name": "get_release_by_tag",
  "description": "Get a specific release by its tag name in a GitHub repository",
  "annotations": {
    "title": "Get a release by tag name",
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
        "description": "Tag name (e.g., 'v1.0.0')"
      }
    }
  }
}
```

## Parameters

### Required
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **tag** (string): Tag name (e.g., 'v1.0.0')

## Example Usage

```json
{
  "name": "get_release_by_tag",
  "arguments": {
    "owner": "sourcegraph",
    "repo": "sourcegraph",
    "tag": "v5.2.0"
  }
}
```

## Return Schema

Returns a release object with the following structure:

```json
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
```

## Implementation Notes

- Uses GitHub's REST API `GET /repos/{owner}/{repo}/releases/tags/{tag}`
- Read-only operation (readOnlyHint: true)
- Returns raw GitHub API response as JSON string
- Can retrieve both published and draft releases
- Tag name must match exactly (case-sensitive)
