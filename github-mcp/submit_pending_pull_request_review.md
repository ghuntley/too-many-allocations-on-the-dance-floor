# submit_pending_pull_request_review

## Description
Submit the requester's latest pending pull request review, normally this is a final step after creating a pending review, adding comments first, unless you know that the user already did the first two steps, you should check before calling this.

## Title
Submit the requester's latest pending pull request review

## Read-Only Hint
false

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number
- **event** (string): The event to perform
  - Enum values: `APPROVE`, `REQUEST_CHANGES`, `COMMENT`

### Optional Parameters
- **body** (string): The text of the review comment

## Input Schema
```json
{
  "annotations": {
    "title": "Submit the requester's latest pending pull request review",
    "readOnlyHint": false
  },
  "description": "Submit the requester's latest pending pull request review, normally this is a final step after creating a pending review, adding comments first, unless you know that the user already did the first two steps, you should check before calling this.",
  "inputSchema": {
    "properties": {
      "body": {
        "description": "The text of the review comment",
        "type": "string"
      },
      "event": {
        "description": "The event to perform",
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
      "event"
    ],
    "type": "object"
  },
  "name": "submit_pending_pull_request_review"
}
```

## Return Schema
Returns success message: "pending pull request review successfully submitted"

## Example Usage

### Approve a pull request
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "event": "APPROVE",
  "body": "Changes look great! Approving this PR."
}
```

### Request changes
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "event": "REQUEST_CHANGES",
  "body": "Please address the comments before merging."
}
```

### Submit as comment only
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "event": "COMMENT"
}
```

## Implementation Notes
- Requires a pending review to already exist for the current user
- Uses GitHub GraphQL API to submit pending pull request reviews
- First gets the current user's latest pending review for the specified PR
- Validates that the review exists and is in PENDING state
- Submits the review with the specified event type and optional body
- Once submitted, the review becomes visible to the PR author and other collaborators
- This is typically the final step in a multi-step review process:
  1. Create pending review
  2. Add comments (optional)
  3. Submit pending review (this tool)
