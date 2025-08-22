# create_gist

Create a new gist.

## Description
This tool creates a new GitHub gist with a single file. Gists can be public or private and are useful for sharing code snippets, configuration files, or other text content.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `description` | string | No | Description of the gist |
| `filename` | string | Yes | Filename for simple single-file gist creation |
| `content` | string | Yes | Content for simple single-file gist creation |
| `public` | boolean | No | Whether the gist is public (default: false) |

## Return Schema
Returns a JSON object representing the created gist:

```json
{
  "id": "gist_id_123",
  "nodeId": "node_id",
  "htmlUrl": "https://gist.github.com/user/gist_id_123",
  "gitPullUrl": "https://gist.github.com/gist_id_123.git",
  "gitPushUrl": "https://gist.github.com/gist_id_123.git",
  "description": "Gist description",
  "public": false,
  "createdAt": "2023-01-01T00:00:00Z",
  "updatedAt": "2023-01-01T00:00:00Z",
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
  "comments": 0,
  "truncated": false
}
```

## Examples

### Create a simple public gist
```json
{
  "description": "My awesome code snippet",
  "filename": "example.py",
  "content": "print('Hello, World!')",
  "public": true
}
```

### Create a private gist without description
```json
{
  "filename": "config.json",
  "content": "{\n  \"setting\": \"value\"\n}"
}
```

### Create a gist with markdown content
```json
{
  "description": "README template",
  "filename": "README.md",
  "content": "# Project Title\n\nProject description goes here.",
  "public": true
}
```

## Notes
- Private gists (default) are only accessible to you and people you share the link with
- Public gists are discoverable and searchable by anyone
- The filename determines syntax highlighting and language detection
- Created gists include git URLs for cloning and updating via git commands
- Tool modifies data by creating new resources
- Returns complete gist information including generated ID and URLs
