# merge_pull_request

## Description
Merge a pull request in a GitHub repository.

## Tool Schema
```json
{
  "annotations": {
    "title": "Merge pull request",
    "readOnlyHint": false
  },
  "description": "Merge a pull request in a GitHub repository.",
  "inputSchema": {
    "properties": {
      "commit_message": {
        "description": "Extra detail for merge commit",
        "type": "string"
      },
      "commit_title": {
        "description": "Title for merge commit",
        "type": "string"
      },
      "merge_method": {
        "description": "Merge method",
        "enum": [
          "merge",
          "squash",
          "rebase"
        ],
        "type": "string"
      },
      "owner": {
        "description": "Repository owner",
        "type": "string"
      },
      "pullNumber": {
        "description": "Pull request number",
        "type": "number"
      },
      "repo": {
        "description": "Repository name",
        "type": "string"
      }
    },
    "required": [
      "owner",
      "repo",
      "pullNumber"
    ],
    "type": "object"
  },
  "name": "merge_pull_request"
}
```

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number

### Optional Parameters
- **commit_title** (string): Title for merge commit
- **commit_message** (string): Extra detail for merge commit
- **merge_method** (string): Merge method (enum: "merge", "squash", "rebase")

## Merge Methods
- **merge**: Creates a merge commit that combines both branches
- **squash**: Squashes all commits from the head branch into a single commit
- **rebase**: Rebases the head branch onto the base branch without creating a merge commit

## Example Usage
```json
{
  "owner": "myorg",
  "repo": "myrepo",
  "pullNumber": 123,
  "commit_title": "Add new feature (#123)",
  "commit_message": "This PR adds support for new feature X",
  "merge_method": "squash"
}
```

## Return Schema
Returns the merge result object as JSON on success (HTTP 200 OK). The response includes:
- SHA of the merge commit
- Merged status
- Merge commit message and title
- Merge method used

## Error Handling
- Validates all required parameters
- Returns error if pull request cannot be merged
- Handles GitHub API errors with detailed error responses
- Returns validation errors for invalid merge methods
- Provides specific error messages for merge conflicts or branch protection rule violations
