# create_pull_request

## Description
Create a new pull request in a GitHub repository.

## Tool Schema
```json
{
  "annotations": {
    "title": "Open new pull request",
    "readOnlyHint": false
  },
  "description": "Create a new pull request in a GitHub repository.",
  "inputSchema": {
    "properties": {
      "base": {
        "description": "Branch to merge into",
        "type": "string"
      },
      "body": {
        "description": "PR description",
        "type": "string"
      },
      "draft": {
        "description": "Create as draft PR",
        "type": "boolean"
      },
      "head": {
        "description": "Branch containing changes",
        "type": "string"
      },
      "maintainer_can_modify": {
        "description": "Allow maintainer edits",
        "type": "boolean"
      },
      "owner": {
        "description": "Repository owner",
        "type": "string"
      },
      "repo": {
        "description": "Repository name",
        "type": "string"
      },
      "title": {
        "description": "PR title",
        "type": "string"
      }
    },
    "required": [
      "owner",
      "repo",
      "title",
      "head",
      "base"
    ],
    "type": "object"
  },
  "name": "create_pull_request"
}
```

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **title** (string): PR title
- **head** (string): Branch containing changes
- **base** (string): Branch to merge into

### Optional Parameters
- **body** (string): PR description
- **draft** (boolean): Create as draft PR
- **maintainer_can_modify** (boolean): Allow maintainer edits

## Example Usage
```json
{
  "owner": "myorg",
  "repo": "myrepo",
  "title": "Add new feature",
  "head": "feature-branch",
  "base": "main",
  "body": "This PR adds a new feature that...",
  "draft": false,
  "maintainer_can_modify": true
}
```

## Return Schema
Returns the created pull request object as JSON. On success, returns HTTP 201 Created status. The response includes:
- Pull request number
- Pull request URL
- State (open/closed)
- Branch information
- Creation timestamps
- User information

## Error Handling
- Validates all required parameters
- Returns appropriate error messages for invalid parameters
- Handles GitHub API errors with detailed error responses
- Returns validation errors for missing or invalid branches
