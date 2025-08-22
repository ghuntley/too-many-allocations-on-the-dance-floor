# get_issue

Get details of a specific issue in a GitHub repository.

## Description

Retrieves detailed information about a specific issue from a GitHub repository, including metadata, body content, labels, assignees, and other issue properties.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | The owner of the repository |
| `repo` | string | Yes | The name of the repository |
| `issue_number` | number | Yes | The number of the issue |

## Example Usage

```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 1347
}
```

## Return Schema

Returns a JSON object containing complete issue details including:

- Issue metadata (id, number, title, state)
- Issue body content
- User information (author, assignees)
- Labels and milestones
- Creation and update timestamps
- Comment count and other metrics

## Tool Properties

- **Title**: Get issue details
- **Read-only**: Yes
- **Type**: READ operation

## Notes

- Issue numbers are unique within a repository
- Returns full issue object with all GitHub API fields
- Requires appropriate repository access permissions
