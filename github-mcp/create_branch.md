# create_branch

## Description
Create a new branch in a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **branch** (string): Name for new branch

### Optional Parameters
- **from_branch** (string): Source branch (defaults to repo default)

## Input Schema
```json
{
  "properties": {
    "branch": {
      "description": "Name for new branch",
      "type": "string"
    },
    "from_branch": {
      "description": "Source branch (defaults to repo default)",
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
  "branch": "test-branch",
  "from_branch": "main"
}
```

## Annotations
- **Title**: Create branch
- **Read Only Hint**: false
