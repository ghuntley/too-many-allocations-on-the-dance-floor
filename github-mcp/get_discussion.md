# get_discussion

Get a specific discussion by ID.

## Description
This tool retrieves detailed information about a specific GitHub discussion using its discussion number.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | Repository owner |
| `repo` | string | Yes | Repository name |
| `discussionNumber` | number | Yes | Discussion number |

## Return Schema
Returns a JSON object representing the discussion:

```json
{
  "number": 123,
  "title": "Discussion Title",
  "body": "Discussion body content in markdown format",
  "htmlUrl": "https://github.com/owner/repo/discussions/123",
  "createdAt": "2023-01-01T00:00:00Z",
  "discussionCategory": {
    "name": "Category Name"
  }
}
```

## Examples

### Get a specific discussion
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "discussionNumber": 123
}
```

## Notes
- Returns the full discussion body content in markdown format
- Tool is read-only and does not modify any data
- Discussion number is the sequential number shown in the GitHub UI, not the discussion ID
- Uses GraphQL to fetch discussion data for comprehensive information
