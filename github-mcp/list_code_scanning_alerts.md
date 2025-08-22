# list_code_scanning_alerts

## Description
List code scanning alerts in a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): The owner of the repository
- **repo** (string): The name of the repository

### Optional Parameters
- **state** (string): Filter code scanning alerts by state. Defaults to "open"
  - Allowed values: `"open"`, `"closed"`, `"dismissed"`, `"fixed"`
  - Default: `"open"`
- **ref** (string): The Git reference for the results you want to list
- **severity** (string): Filter code scanning alerts by severity
  - Allowed values: `"critical"`, `"high"`, `"medium"`, `"low"`, `"warning"`, `"note"`, `"error"`
- **tool_name** (string): The name of the tool used for code scanning

## Tool Properties
- **Read-only**: Yes
- **User Title**: List code scanning alerts

## Return Schema
Returns a JSON array of code scanning alert objects. Each alert contains:
- Alert metadata (ID, number, state, severity, etc.)
- Rule information (ID, name, description, security severity)
- Tool information (name, version)
- Location details (file path, start/end line, column)
- Instance information
- Created/updated/fixed/dismissed timestamps
- Repository information

## Implementation Details
- Uses GitHub API endpoint: `GET /repos/{owner}/{repo}/code-scanning/alerts`
- Returns marshaled JSON response from `client.CodeScanning.ListAlertsForRepo()`
- Supports filtering by state, ref, severity, and tool name
- Handles pagination through GitHub API's default behavior

## Error Handling
- Returns tool error for invalid parameters
- Returns GitHub API error response for API failures  
- Handles non-200 HTTP status codes with error message from response body

## Example Usage
```json
{
  "tool": "list_code_scanning_alerts",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "state": "open",
    "severity": "high"
  }
}
```

## Example with Minimal Parameters
```json
{
  "tool": "list_code_scanning_alerts", 
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World"
  }
}
```
