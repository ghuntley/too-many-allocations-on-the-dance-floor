# get_pull_request_comments

## Description
Get comments for a specific pull request.

## Tool Annotations
- **Title**: Get pull request comments
- **Read-Only**: true

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name  
- **pullNumber** (number): Pull request number

## Input Schema
```json
{
  "type": "object",
  "properties": {
    "owner": {
      "description": "Repository owner",
      "type": "string"
    },
    "repo": {
      "description": "Repository name",
      "type": "string"
    },
    "pullNumber": {
      "description": "Pull request number",
      "type": "number"
    }
  },
  "required": [
    "owner",
    "repo", 
    "pullNumber"
  ]
}
```

## Implementation Details
- Uses GitHub API `client.PullRequests.ListComments()` method
- Sets pagination with `PerPage: 100` for optimal performance
- Handles HTTP status codes and error responses
- Returns JSON marshaled response of pull request comments

## Return Schema
Returns a JSON string containing an array of GitHub pull request comment objects. Each comment object includes fields like:
- Comment ID
- User information
- Comment body/content
- Creation and update timestamps
- Associated file paths and line numbers (for review comments)
- Reaction counts and other metadata

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "pullNumber": 1
}
```

## Error Handling
- Validates required parameters (owner, repo, pullNumber)
- Returns appropriate error messages for missing parameters
- Handles GitHub API errors with detailed error responses
- Manages HTTP response reading and JSON marshaling errors
