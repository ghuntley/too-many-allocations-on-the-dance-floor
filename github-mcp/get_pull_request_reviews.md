# get_pull_request_reviews

## Description
Get reviews for a specific pull request.

## Tool Annotations
- **Title**: Get pull request reviews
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
- Uses GitHub API `client.PullRequests.ListReviews()` method
- No pagination options specified (uses GitHub API defaults)
- Handles HTTP status codes and error responses
- Returns JSON marshaled response of pull request reviews

## Return Schema
Returns a JSON string containing an array of GitHub pull request review objects. Each review object includes fields like:
- Review ID
- User information (reviewer)
- Review state (APPROVED, CHANGES_REQUESTED, COMMENTED, etc.)
- Review body/content
- Submission timestamps
- Associated commit SHA
- Review comments and other metadata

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
