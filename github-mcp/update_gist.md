# update_gist

Update an existing gist.

## Description
This tool updates an existing GitHub gist by modifying its content, description, or adding/updating files. You can update specific files within the gist while leaving others unchanged.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `gist_id` | string | Yes | ID of the gist to update |
| `description` | string | No | Updated description of the gist |
| `filename` | string | Yes | Filename to update or create |
| `content` | string | Yes | Content for the file |

## Return Schema
Returns a JSON object representing the updated gist:

```json
{
  "id": "gist_id_123",
  "nodeId": "node_id",
  "htmlUrl": "https://gist.github.com/user/gist_id_123",
  "gitPullUrl": "https://gist.github.com/gist_id_123.git",
  "gitPushUrl": "https://gist.github.com/gist_id_123.git",
  "description": "Updated gist description",
  "public": false,
  "createdAt": "2023-01-01T00:00:00Z",
  "updatedAt": "2023-01-02T12:00:00Z",
  "files": {
    "filename.txt": {
      "filename": "filename.txt",
      "type": "text/plain",
      "language": "Text",
      "rawUrl": "https://gist.githubusercontent.com/...",
      "size": 156,
      "truncated": false,
      "content": "updated file content"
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

### Update gist content and description
```json
{
  "gist_id": "abc123def456",
  "description": "Updated description",
  "filename": "example.py",
  "content": "print('Updated Hello, World!')"
}
```

### Update only the file content
```json
{
  "gist_id": "abc123def456",
  "filename": "script.js",
  "content": "console.log('New content');"
}
```

### Add a new file to existing gist
```json
{
  "gist_id": "abc123def456",
  "filename": "new-file.md",
  "content": "# New File\n\nThis is a new file added to the gist."
}
```

## Notes
- Only the gist owner can update their gists
- If the specified filename already exists, it will be updated; otherwise, a new file is added
- Other files in the gist remain unchanged when updating specific files
- The `updatedAt` timestamp reflects the last modification time
- To delete a file from a gist, set its content to null (not supported by this simplified tool)
- Tool modifies existing resources
- Returns complete updated gist information
- File changes are immediately visible and the git repository is updated
