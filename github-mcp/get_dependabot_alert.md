# get_dependabot_alert

## Description
Get details of a specific dependabot alert in a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): The owner of the repository
- **repo** (string): The name of the repository
- **alertNumber** (number): The number of the alert

### Optional Parameters
None

## Tool Properties
- **Read-only**: Yes
- **User Title**: Get dependabot alert

## Return Schema
Returns a JSON object containing the dependabot alert details from the GitHub API. The response includes:
- Alert metadata (number, state, dependency information)
- Security advisory details (GHSA ID, CVE ID, summary, description, severity)
- Security vulnerability information (package, vulnerable version ranges)
- Dependency information (package name, manifest path, scope)
- Resolution details (fixed in version, dismissed at, etc.)
- Repository information
- Created/updated timestamps

## Implementation Details
- Uses GitHub API endpoint: `GET /repos/{owner}/{repo}/dependabot/alerts/{alert_number}`
- Returns marshaled JSON response from `client.Dependabot.GetRepoAlert()`
- Handles HTTP error responses and API rate limiting
- Automatically closes response body after processing

## Error Handling
- Returns tool error for invalid parameters
- Returns GitHub API error response for API failures with detailed error message including alert number
- Handles non-200 HTTP status codes with error message from response body

## Example Usage
```json
{
  "tool": "get_dependabot_alert",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "alertNumber": 1
  }
}
```
