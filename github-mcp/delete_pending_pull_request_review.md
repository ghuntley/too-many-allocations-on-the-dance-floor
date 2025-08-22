# delete_pending_pull_request_review

## Description
Delete the requester's latest pending pull request review. Use this after the user decides not to submit a pending review, if you don't know if they already created one then check first.

## Title
Delete the requester's latest pending pull request review

## Read-Only Hint
false

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number

## Input Schema
```json
{
  "annotations": {
    "title": "Delete the requester's latest pending pull request review",
    "readOnlyHint": false
  },
  "description": "Delete the requester's latest pending pull request review. Use this after the user decides not to submit a pending review, if you don't know if they already created one then check first.",
  "inputSchema": {
    "properties": {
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
  "name": "delete_pending_pull_request_review"
}
```

## Return Schema
Returns success message: "pending pull request review successfully deleted"

## Example Usage
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123
}
```

## Implementation Notes
- Requires a pending review to already exist for the current user
- Uses GitHub GraphQL API to delete pending pull request reviews
- First gets the current user's latest pending review for the specified PR
- Validates that the review exists and is in PENDING state
- Deletes the pending review and any associated comments
- Use this when the user decides not to proceed with submitting a review
- Only deletes pending reviews - submitted reviews cannot be deleted through this tool
- This is useful for cleaning up draft reviews that are no longer needed
