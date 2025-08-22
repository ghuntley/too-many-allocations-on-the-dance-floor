# create_and_submit_pull_request_review

## Description
Create and submit a review for a pull request without review comments.

## Title
Create and submit a pull request review without comments

## Read-Only Hint
false

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number
- **body** (string): Review comment text
- **event** (string): Review action to perform
  - Enum values: `APPROVE`, `REQUEST_CHANGES`, `COMMENT`

### Optional Parameters
- **commitID** (string): SHA of commit to review

## Input Schema
```json
{
  "annotations": {
    "title": "Create and submit a pull request review without comments",
    "readOnlyHint": false
  },
  "description": "Create and submit a review for a pull request without review comments.",
  "inputSchema": {
    "properties": {
      "body": {
        "description": "Review comment text",
        "type": "string"
      },
      "commitID": {
        "description": "SHA of commit to review",
        "type": "string"
      },
      "event": {
        "description": "Review action to perform",
        "enum": [
          "APPROVE",
          "REQUEST_CHANGES",
          "COMMENT"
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
      "pullNumber",
      "body",
      "event"
    ],
    "type": "object"
  },
  "name": "create_and_submit_pull_request_review"
}
```

## Return Schema
Returns success message: "pull request review submitted successfully"

## Example Usage
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "body": "This looks good to me!",
  "event": "APPROVE",
  "commitID": "a1b2c3d4e5f6"
}
```

## Implementation Notes
- Uses GitHub GraphQL API for creating pull request reviews
- First looks up the pull request GraphQL ID using owner, repo, and pull number
- Creates and immediately submits the review with the specified event type
- Only creates reviews without review comments - use other tools for adding line-specific comments
