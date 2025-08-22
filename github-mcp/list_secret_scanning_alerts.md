# list_secret_scanning_alerts

## Description
List secret scanning alerts in a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): The owner of the repository
- **repo** (string): The name of the repository

### Optional Parameters
- **state** (string): Filter by state
  - Allowed values: `"open"`, `"resolved"`
- **secret_type** (string): A comma-separated list of secret types to return. All default secret patterns are returned. To return generic patterns, pass the token name(s) in the parameter
- **resolution** (string): Filter by resolution
  - Allowed values: `"false_positive"`, `"wont_fix"`, `"revoked"`, `"pattern_edited"`, `"pattern_deleted"`, `"used_in_tests"`

## Tool Properties
- **Read-only**: Yes
- **User Title**: List secret scanning alerts

## Return Schema
Returns a JSON array of secret scanning alert objects. Each alert contains:
- Alert metadata (number, state, resolution, etc.)
- Secret information (type, detected at timestamp)
- Location details (file path, start/end line, commit SHA)
- Repository information
- Resolution details (resolved by, resolved at, resolution comment)
- Push protection information
- Validity status and timestamps

## Implementation Details
- Uses GitHub API endpoint: `GET /repos/{owner}/{repo}/secret-scanning/alerts`
- Returns marshaled JSON response from `client.SecretScanning.ListAlertsForRepo()`
- Supports filtering by state, secret type, and resolution
- Handles pagination through GitHub API's default behavior

## Error Handling
- Returns tool error for invalid parameters
- Returns GitHub API error response for API failures with detailed error message including repository path
- Handles non-200 HTTP status codes with error message from response body

## Example Usage
```json
{
  "tool": "list_secret_scanning_alerts",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "state": "open"
  }
}
```

## Example with Secret Type Filter
```json
{
  "tool": "list_secret_scanning_alerts",
  "arguments": {
    "owner": "octocat", 
    "repo": "Hello-World",
    "secret_type": "github_token,api_key"
  }
}
```

## Example with Resolution Filter
```json
{
  "tool": "list_secret_scanning_alerts",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World", 
    "state": "resolved",
    "resolution": "revoked"
  }
}
```
