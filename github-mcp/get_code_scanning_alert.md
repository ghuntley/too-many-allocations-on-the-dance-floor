# get_code_scanning_alert

## Description
Get details of a specific code scanning alert in a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): The owner of the repository
- **repo** (string): The name of the repository  
- **alertNumber** (number): The number of the alert

### Optional Parameters
None

## Tool Properties
- **Read-only**: Yes
- **User Title**: Get code scanning alert

## Return Schema
Returns a JSON object containing the code scanning alert details from the GitHub API. The response includes:
- Alert metadata (ID, number, state, severity, etc.)
- Rule information (ID, name, description, severity level)
- Tool information (name, version)
- Location details (file path, start/end line, column)
- Instance information
- Fixed/dismissed status and timestamps

## Implementation Details
- Uses GitHub API endpoint: `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}`
- Returns marshaled JSON response from `client.CodeScanning.GetAlert()`
- Handles HTTP error responses and API rate limiting
- Automatically closes response body after processing

## Error Handling
- Returns tool error for invalid parameters
- Returns GitHub API error response for API failures
- Handles non-200 HTTP status codes with error message from response body

## Example Usage
```json
{
  "tool": "get_code_scanning_alert",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World", 
    "alertNumber": 42
  }
}
```
