# update_pull_request

## Description
Update an existing pull request in a GitHub repository.

## Tool Schema
```json
{
  "annotations": {
    "title": "Edit pull request",
    "readOnlyHint": false
  },
  "description": "Update an existing pull request in a GitHub repository.",
  "inputSchema": {
    "properties": {
      "base": {
        "description": "New base branch name",
        "type": "string"
      },
      "body": {
        "description": "New description",
        "type": "string"
      },
      "draft": {
        "description": "Mark pull request as draft (true) or ready for review (false)",
        "type": "boolean"
      },
      "maintainer_can_modify": {
        "description": "Allow maintainer edits",
        "type": "boolean"
      },
      "owner": {
        "description": "Repository owner",
        "type": "string"
      },
      "pullNumber": {
        "description": "Pull request number to update",
        "type": "number"
      },
      "repo": {
        "description": "Repository name",
        "type": "string"
      },
      "reviewers": {
        "description": "GitHub usernames to request reviews from",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "state": {
        "description": "New state",
        "enum": [
          "open",
          "closed"
        ],
        "type": "string"
      },
      "title": {
        "description": "New title",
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
  "name": "update_pull_request"
}
```

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number to update

### Optional Parameters
- **title** (string): New title
- **body** (string): New description
- **state** (string): New state (enum: "open", "closed")
- **draft** (boolean): Mark pull request as draft (true) or ready for review (false)
- **base** (string): New base branch name
- **maintainer_can_modify** (boolean): Allow maintainer edits
- **reviewers** (string[]): GitHub usernames to request reviews from

## Example Usage
```json
{
  "owner": "myorg",
  "repo": "myrepo",
  "pullNumber": 123,
  "title": "Updated feature implementation",
  "body": "This PR has been updated to include...",
  "draft": false,
  "reviewers": ["user1", "user2"]
}
```

## Special Functionality

### Draft Status Changes
The tool uses GitHub's GraphQL API to handle draft status changes:
- Converting to draft uses `convertPullRequestToDraft` mutation
- Marking ready for review uses `markPullRequestReadyForReview` mutation

### Reviewer Requests
Uses the REST API to request reviewers via the `RequestReviewers` endpoint.

## Return Schema
Returns the updated pull request object as JSON. The response includes:
- Updated pull request details
- Current state and metadata
- Branch information
- Review status

## Error Handling
- Validates required parameters
- Returns error if no update parameters are provided
- Handles REST API updates (title, body, state, base, maintainer_can_modify)
- Handles GraphQL mutations for draft status changes
- Manages reviewer request failures separately
- Returns appropriate error messages for each operation type
