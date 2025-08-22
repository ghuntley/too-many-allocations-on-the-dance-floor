# update_pull_request_branch

## Description
Update the branch of a pull request with the latest changes from the base branch.

## Tool Schema
```json
{
  "annotations": {
    "title": "Update pull request branch",
    "readOnlyHint": false
  },
  "description": "Update the branch of a pull request with the latest changes from the base branch.",
  "inputSchema": {
    "properties": {
      "expectedHeadSha": {
        "description": "The expected SHA of the pull request's HEAD ref",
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
  "name": "update_pull_request_branch"
}
```

## Parameters

### Required Parameters
- **owner** (string): Repository owner
- **repo** (string): Repository name
- **pullNumber** (number): Pull request number

### Optional Parameters
- **expectedHeadSha** (string): The expected SHA of the pull request's HEAD ref for conflict prevention

## Functionality
This tool updates the pull request's head branch with the latest changes from the base branch. This is commonly used to:
- Resolve merge conflicts by bringing in recent changes
- Update feature branches with latest main/master branch changes
- Ensure the PR is up-to-date before merging

## Expected Head SHA
The `expectedHeadSha` parameter provides conflict resolution by ensuring the update only proceeds if the head branch is at the expected commit. This prevents race conditions when multiple updates are attempted simultaneously.

## Example Usage
```json
{
  "owner": "myorg",
  "repo": "myrepo",
  "pullNumber": 123,
  "expectedHeadSha": "a1b2c3d4e5f6789012345678901234567890abcd"
}
```

## Return Schema
- **Success (HTTP 202 Accepted)**: Returns update result object as JSON
- **In Progress**: Returns text message "Pull request branch update is in progress"

## Special Handling
The tool includes special logic for handling asynchronous updates:
- HTTP 202 (Accepted) responses indicate the update is in progress
- The tool checks for `acceptedError` conditions and handles them appropriately
- Long-running updates are handled gracefully with appropriate status messages

## Error Handling
- Validates all required parameters
- Handles GitHub API errors with detailed error responses
- Returns specific messages for updates already in progress
- Provides conflict resolution when expectedHeadSha is provided
- Returns appropriate errors for invalid pull request states
