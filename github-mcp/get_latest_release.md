# get_latest_release

Get the latest release in a GitHub repository.

## Description

This tool retrieves information about the latest published release in a GitHub repository.

## Tool Schema

```json
{
  "name": "get_latest_release",
  "description": "Get the latest release in a GitHub repository",
  "annotations": {
    "title": "Get latest release",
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
      }
    }
  }
}
```

## Parameters

### Required
- **owner** (string): Repository owner
- **repo** (string): Repository name

## Example Usage

```json
{
  "name": "get_latest_release",
  "arguments": {
    "owner": "sourcegraph",
    "repo": "sourcegraph"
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

- Uses GitHub's REST API `GET /repos/{owner}/{repo}/releases/latest`
- Read-only operation (readOnlyHint: true)
- Returns raw GitHub API response as JSON string
- Only returns published releases (excludes drafts)
- Excludes pre-releases unless they are the only releases available
