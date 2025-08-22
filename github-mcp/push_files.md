# push_files

## Description
Push multiple files to a GitHub repository in a single commit.

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **branch** (string): Branch to push to
- **files** (array): Array of file objects to push, each object with path (string) and content (string)
- **message** (string): Commit message

### Files Array Schema
Each file object must contain:
- **path** (string): Path to the file
- **content** (string): File content

## Input Schema
```json
{
  "properties": {
    "branch": {
      "description": "Branch to push to",
      "type": "string"
    },
    "files": {
      "description": "Array of file objects to push, each object with path (string) and content (string)",
      "items": {
        "additionalProperties": false,
        "properties": {
          "content": {
            "description": "file content",
            "type": "string"
          },
          "path": {
            "description": "path to the file",
            "type": "string"
          }
        },
        "required": [
          "path",
          "content"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "message": {
      "description": "Commit message",
      "type": "string"
    },
    "owner": {
      "description": "Repository owner",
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
    "branch",
    "files",
    "message"
  ],
  "type": "object"
}
```

## Example Usage
```json
{
  "owner": "myuser",
  "repo": "myrepo",
  "branch": "main",
  "files": [
    {
      "path": "src/main.js",
      "content": "console.log('Hello World!');"
    },
    {
      "path": "README.md",
      "content": "# My Project\n\nThis is a test project."
    }
  ],
  "message": "Add initial files"
}
```

## Annotations
- **Title**: Push files to repository
- **Read Only Hint**: false
