# list_dependabot_alerts

## Description
List dependabot alerts in a GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): The owner of the repository
- **repo** (string): The name of the repository

### Optional Parameters
- **state** (string): Filter dependabot alerts by state. Defaults to "open"
  - Allowed values: `"open"`, `"fixed"`, `"dismissed"`, `"auto_dismissed"`
  - Default: `"open"`
- **severity** (string): Filter dependabot alerts by severity
  - Allowed values: `"low"`, `"medium"`, `"high"`, `"critical"`

## Tool Properties
- **Read-only**: Yes
- **User Title**: List dependabot alerts

## Return Schema
Returns a JSON array of dependabot alert objects. Each alert contains:
- Alert metadata (number, state, dependency information)
- Security advisory details (GHSA ID, CVE ID, summary, description, severity)
- Security vulnerability information (package, vulnerable version ranges, first/fixed versions)
- Dependency information (package name, manifest path, scope)
- Resolution details (dismissed by, dismissed at, dismissed reason, etc.)
- Repository information
- Created/updated/fixed timestamps

## Implementation Details
- Uses GitHub API endpoint: `GET /repos/{owner}/{repo}/dependabot/alerts`
- Returns marshaled JSON response from `client.Dependabot.ListRepoAlerts()`
- Supports filtering by state and severity
- Handles pagination through GitHub API's default behavior

## Error Handling
- Returns tool error for invalid parameters
- Returns GitHub API error response for API failures with detailed error message including repository path
- Handles non-200 HTTP status codes with error message from response body

## Example Usage
```json
{
  "tool": "list_dependabot_alerts",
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
  "tool": "list_dependabot_alerts",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World"
  }
}
```

## Example Filtering by Severity Only
```json
{
  "tool": "list_dependabot_alerts",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "severity": "critical"
  }
}
```
