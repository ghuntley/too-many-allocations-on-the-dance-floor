# create_repository

## Description
Create a new GitHub repository in your account.

## Parameters

### Required Parameters
- **name** (string): Repository name

### Optional Parameters
- **description** (string): Repository description
- **private** (boolean): Whether repo should be private
- **autoInit** (boolean): Initialize with README

## Input Schema
```json
{
  "properties": {
    "autoInit": {
      "description": "Initialize with README",
      "type": "boolean"
    },
    "description": {
      "description": "Repository description",
      "type": "string"
    },
    "name": {
      "description": "Repository name",
      "type": "string"
    },
    "private": {
      "description": "Whether repo should be private",
      "type": "boolean"
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

## Example Usage
```json
{
  "name": "my-new-repo",
  "description": "A test repository",
  "private": false,
  "autoInit": true
}
```

## Annotations
- **Title**: Create repository
- **Read Only Hint**: false
