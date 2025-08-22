# create_pending_pull_request_review

## Description
Create a pending review for a pull request. Call this first before attempting to add comments to a pending review, and ultimately submitting it. A pending pull request review means a pull request review, it is pending because you create it first and submit it later, and the PR author will not see it until it is submitted.

## Title
Create pending pull request review

## Read-Only Hint
false

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number

### Optional Parameters
- **commitID** (string): SHA of commit to review

## Input Schema
```json
{
  "annotations": {
    "title": "Create pending pull request review",
    "readOnlyHint": false
  },
  "description": "Create a pending review for a pull request. Call this first before attempting to add comments to a pending review, and ultimately submitting it. A pending pull request review means a pull request review, it is pending because you create it first and submit it later, and the PR author will not see it until it is submitted.",
  "inputSchema": {
    "properties": {
      "commitID": {
        "description": "SHA of commit to review",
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
  "name": "create_pending_pull_request_review"
}
```

## Return Schema
Returns success message: "pending pull request created"

## Example Usage
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "commitID": "a1b2c3d4e5f6"
}
```

## Implementation Notes
- Uses GitHub GraphQL API for creating pending pull request reviews
- First looks up the pull request GraphQL ID using owner, repo, and pull number
- Creates a pending review that can be populated with comments before submission
- The review will not be visible to the PR author until it is submitted
- Only one pending review can exist at a time per user
- Event type is omitted since this always creates a pending review
