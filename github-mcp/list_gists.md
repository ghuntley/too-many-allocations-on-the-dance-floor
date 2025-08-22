# list_gists

List gists for a user.

## Description
This tool retrieves a list of GitHub gists for a specified user or for the authenticated user. It supports filtering by update time and standard pagination.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `username` | string | No | GitHub username (omit for authenticated user's gists) |
| `since` | string | No | Only gists updated after this time (ISO 8601 timestamp) |
| `page` | number | No | Page number for pagination (default: 1) |
| `perPage` | number | No | Number of items per page (default: 30, max: 100) |

## Return Schema
Returns a JSON array of gist objects:

```json
[
  {
    "id": "gist_id_123",
    "nodeId": "node_id",
    "htmlUrl": "https://gist.github.com/user/gist_id_123",
    "gitPullUrl": "https://gist.github.com/gist_id_123.git",
    "gitPushUrl": "https://gist.github.com/gist_id_123.git",
    "description": "Gist description",
    "public": true,
    "createdAt": "2023-01-01T00:00:00Z",
    "updatedAt": "2023-01-02T00:00:00Z",
    "files": {
      "filename.txt": {
        "filename": "filename.txt",
        "type": "text/plain",
        "language": "Text",
        "rawUrl": "https://gist.githubusercontent.com/...",
        "size": 123,
        "truncated": false,
        "content": "file content"
      }
    },
    "user": {
      "login": "username",
      "id": 12345,
      "nodeId": "user_node_id",
      "avatarUrl": "https://avatars.githubusercontent.com/...",
      "htmlUrl": "https://github.com/username",
      "type": "User"
    },
    "commentsUrl": "https://api.github.com/gists/gist_id_123/comments",
    "comments": 2,
    "truncated": false
  }
]
```

## Examples

### List gists for a specific user
```json
{
  "username": "octocat"
}
```

### List authenticated user's gists
```json
{}
```

### List gists updated after a specific date
```json
{
  "username": "octocat",
  "since": "2023-01-01T00:00:00Z"
}
```

### List gists with pagination
```json
{
  "username": "octocat",
  "page": 2,
  "perPage": 10
}
```

## Notes
- When `username` is omitted, returns gists for the authenticated user
- The `since` parameter must be in ISO 8601 format (YYYY-MM-DDTHH:MM:SSZ)
- Returns complete gist information including files, metadata, and owner details
- Uses REST API pagination (page-based, not cursor-based)
- Tool is read-only and does not modify any data
- File content may be truncated for large files; use the `rawUrl` to get complete content
