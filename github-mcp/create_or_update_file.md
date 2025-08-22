# create_or_update_file

## Description
Create or update a single file in a GitHub repository. If updating, you must provide the SHA of the file you want to update. Use this tool to create or update a file in a GitHub repository remotely; do not use it for local file operations.

## Parameters

### Required Parameters
- **owner** (string): Repository owner (username or organization)
- **repo** (string): Repository name
- **path** (string): Path where to create/update the file
- **content** (string): Content of the file
- **message** (string): Commit message
- **branch** (string): Branch to create/update the file in

### Optional Parameters
- **sha** (string): Required if updating an existing file. The blob SHA of the file being replaced.

## Input Schema
```json
{
  "properties": {
    "branch": {
      "description": "Branch to create/update the file in",
      "type": "string"
    },
    "content": {
      "description": "Content of the file",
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
      "description": "Path where to create/update the file",
      "type": "string"
    },
    "repo": {
      "description": "Repository name",
      "type": "string"
    },
    "sha": {
      "description": "Required if updating an existing file. The blob SHA of the file being replaced.",
      "type": "string"
    }
  },
  "required": [
    "owner",
    "repo",
    "path",
    "content",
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
  "path": "test-file.txt",
  "content": "Created by e2e test",
  "message": "Add test file",
  "branch": "test-branch"
}
```

## Annotations
- **Title**: Create or update file
- **Read Only Hint**: false
