# get_pull_request_diff

## Description
Get the diff of a pull request.

## Tool Annotations
- **Title**: Get pull request diff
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
- Uses GitHub API `client.PullRequests.GetRaw()` method with `github.RawOptions{Type: github.Diff}`
- Parameter handling uses mapstructure to decode request parameters into a structured format
- Handles HTTP status codes and error responses
- Returns raw diff content as text

## Return Schema
Returns the raw diff content as a text string in unified diff format. The diff shows:
- File changes with `+++` and `---` headers
- Line-by-line changes with `+` for additions and `-` for deletions
- Context lines around changes
- File metadata and change statistics

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "pullNumber": 1
}
```

## Error Handling
- Uses mapstructure for parameter validation and decoding
- Returns appropriate error messages for invalid parameters
- Handles GitHub API errors with detailed error responses
- Manages HTTP response reading errors
- Ensures proper resource cleanup with deferred response body closure
