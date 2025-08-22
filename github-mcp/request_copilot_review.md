# request_copilot_review

## Description
Request a GitHub Copilot code review for a pull request. Use this for automated feedback on pull requests, usually before requesting a human reviewer.

## Tool Schema
```json
{
  "annotations": {
    "title": "Request Copilot review",
    "readOnlyHint": false
  },
  "description": "Request a GitHub Copilot code review for a pull request. Use this for automated feedback on pull requests, usually before requesting a human reviewer.",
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
  "name": "request_copilot_review"
}
```

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number

## Functionality
This tool requests a code review from GitHub Copilot by adding `copilot-pull-request-reviewer[bot]` as a reviewer to the pull request. The Copilot reviewer will:
- Analyze the code changes in the pull request
- Provide automated feedback on code quality
- Suggest improvements and potential issues
- Comment on specific lines or sections of code

## Use Cases
- Get automated feedback before requesting human reviews
- Identify potential bugs or code quality issues early
- Receive suggestions for code improvements
- Ensure code follows best practices

## Availability
**Note**: This tool will not work on GitHub Enterprise Server (GHES) where this feature is unsupported. It only works on GitHub.com repositories with Copilot enabled.

## Example Usage
```json
{
  "owner": "myorg",
  "repo": "myrepo",
  "pullNumber": 123
}
```

## Return Schema
- **Success (HTTP 201 Created)**: Returns empty string on successful review request
- **Failure**: Returns detailed error messages for unsuccessful requests

## Implementation Details
The tool uses GitHub's REST API `RequestReviewers` endpoint with the special bot username `copilot-pull-request-reviewer[bot]` to trigger the Copilot review process.

## Error Handling
- Validates all required parameters
- Returns appropriate error messages for invalid parameters
- Handles GitHub API errors with detailed error responses
- Provides specific error messages if Copilot reviews are not available for the repository
- Returns validation errors for non-existent pull requests
