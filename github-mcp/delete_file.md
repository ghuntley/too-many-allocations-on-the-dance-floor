# delete_file

## Description
Delete a file from a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): Repository owner (username or organization)
- **repo** (string): Repository name
- **path** (string): Path to the file to delete
- **message** (string): Commit message
- **branch** (string): Branch to delete the file from

## Input Schema
```json
{
  "properties": {
    "branch": {
      "description": "Branch to delete the file from",
      "type": "string"
    },
    "message": {
      "description": "Commit message",
      "type": "string"
    },
    "owner": {
      "description": "Repository owner (username or organization)",
      "type": "string"
    },
    "path": {
      "description": "Path to the file to delete",
      "type": "string"
    },
    "repo": {
      "description": "Repository name",
      "type": "string"
    }
  },
  "required": [
    "owner",
    "repo",
    "path",
    "message",
    "branch"
  ],
  "type": "object"
}
```

## Example Usage
```json
{
  "owner": "myuser",
  "repo": "myrepo",
  "path": "obsolete-file.txt",
  "message": "Remove obsolete file",
  "branch": "main"
}
```

## Annotations
- **Title**: Delete file
- **Read Only Hint**: false
- **Destructive Hint**: true

## Special Notes
This tool has a destructive hint annotation indicating it performs destructive operations. It uses a specialized implementation to ensure commit signing works properly.
