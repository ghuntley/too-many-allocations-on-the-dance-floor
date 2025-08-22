# add_comment_to_pending_review

## Description
Add review comment to the requester's latest pending pull request review. A pending review needs to already exist to call this (check with the user if not sure).

## Title
Add review comment to the requester's latest pending pull request review

## Read-Only Hint
false

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number
- **path** (string): The relative path to the file that necessitates a comment
- **body** (string): The text of the review comment
- **subjectType** (string): The level at which the comment is targeted
  - Enum values: `FILE`, `LINE`

### Optional Parameters
- **line** (number): The line of the blob in the pull request diff that the comment applies to. For multi-line comments, the last line of the range
- **side** (string): The side of the diff to comment on. LEFT indicates the previous state, RIGHT indicates the new state
  - Enum values: `LEFT`, `RIGHT`
- **startLine** (number): For multi-line comments, the first line of the range that the comment applies to
- **startSide** (string): For multi-line comments, the starting side of the diff that the comment applies to. LEFT indicates the previous state, RIGHT indicates the new state
  - Enum values: `LEFT`, `RIGHT`

## Input Schema
```json
{
  "annotations": {
    "title": "Add review comment to the requester's latest pending pull request review",
    "readOnlyHint": false
  },
  "description": "Add review comment to the requester's latest pending pull request review. A pending review needs to already exist to call this (check with the user if not sure).",
  "inputSchema": {
    "properties": {
      "body": {
        "description": "The text of the review comment",
        "type": "string"
      },
      "line": {
        "description": "The line of the blob in the pull request diff that the comment applies to. For multi-line comments, the last line of the range",
        "type": "number"
      },
      "owner": {
        "description": "Repository owner",
        "type": "string"
      },
      "path": {
        "description": "The relative path to the file that necessitates a comment",
        "type": "string"
      },
      "pullNumber": {
        "description": "Pull request number",
        "type": "number"
      },
      "repo": {
        "description": "Repository name",
        "type": "string"
      },
      "side": {
        "description": "The side of the diff to comment on. LEFT indicates the previous state, RIGHT indicates the new state",
        "enum": [
          "LEFT",
          "RIGHT"
        ],
        "type": "string"
      },
      "startLine": {
        "description": "For multi-line comments, the first line of the range that the comment applies to",
        "type": "number"
      },
      "startSide": {
        "description": "For multi-line comments, the starting side of the diff that the comment applies to. LEFT indicates the previous state, RIGHT indicates the new state",
        "enum": [
          "LEFT",
          "RIGHT"
        ],
        "type": "string"
      },
      "subjectType": {
        "description": "The level at which the comment is targeted",
        "enum": [
          "FILE",
          "LINE"
        ],
        "type": "string"
      }
    },
    "required": [
      "owner",
      "repo",
      "pullNumber",
      "path",
      "body",
      "subjectType"
    ],
    "type": "object"
  },
  "name": "add_comment_to_pending_review"
}
```

## Return Schema
Returns success message: "pull request review comment successfully added to pending review"

## Example Usage

### File-level comment
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "path": "src/main.js",
  "body": "This file looks good overall.",
  "subjectType": "FILE"
}
```

### Line-specific comment
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "path": "src/main.js",
  "body": "This variable name could be more descriptive.",
  "subjectType": "LINE",
  "line": 42,
  "side": "RIGHT"
}
```

### Multi-line comment
```json
{
  "owner": "sourcegraph",
  "repo": "my-repo",
  "pullNumber": 123,
  "path": "src/main.js",
  "body": "This entire function could be simplified.",
  "subjectType": "LINE",
  "startLine": 10,
  "line": 20,
  "side": "RIGHT",
  "startSide": "RIGHT"
}
```

## Implementation Notes
- Requires a pending review to already exist for the current user
- Uses GitHub GraphQL API to add review thread comments
- First gets the current user's latest pending review for the specified PR
- Validates that the review exists and is in PENDING state
- Creates a review thread comment with the specified parameters
- Supports both file-level and line-specific comments
- For line comments, specify the line number and optionally the side (LEFT/RIGHT)
- For multi-line comments, specify both startLine and line parameters
