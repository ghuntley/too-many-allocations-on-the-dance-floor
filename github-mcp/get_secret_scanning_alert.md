# get_secret_scanning_alert

## Description
Get details of a specific secret scanning alert in a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): The owner of the repository
- **repo** (string): The name of the repository
- **alertNumber** (number): The number of the alert

### Optional Parameters
None

## Tool Properties
- **Read-only**: Yes
- **User Title**: Get secret scanning alert

## Return Schema
Returns a JSON object containing the secret scanning alert details from the GitHub API. The response includes:
- Alert metadata (number, state, resolution, etc.)
- Secret information (type, detected at timestamp)
- Location details (file path, start/end line, commit SHA)
- Repository information
- Resolution details (resolved by, resolved at, resolution comment)
- Push protection bypass information
- Validity status

## Implementation Details
- Uses GitHub API endpoint: `GET /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}`
- Returns marshaled JSON response from `client.SecretScanning.GetAlert()`
- Handles HTTP error responses and API rate limiting
- Automatically closes response body after processing

## Error Handling
- Returns tool error for invalid parameters
- Returns GitHub API error response for API failures with detailed error message including alert number
- Handles non-200 HTTP status codes with error message from response body

## Example Usage
```json
{
  "tool": "get_secret_scanning_alert",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "alertNumber": 123
  }
}
```
