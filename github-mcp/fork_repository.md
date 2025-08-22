# fork_repository

## Description
Fork a GitHub repository to your account or specified organization.

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name

### Optional Parameters
- **organization** (string): Organization to fork to

## Input Schema
```json
{
  "properties": {
    "organization": {
      "description": "Organization to fork to",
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
    "repo"
  ],
  "type": "object"
}
```

## Example Usage
```json
{
  "owner": "upstream-owner",
  "repo": "upstream-repo",
  "organization": "my-org"
}
```

## Annotations
- **Title**: Fork repository
- **Read Only Hint**: false
