# list_discussion_categories

List discussion categories with their id and name, for a repository or organisation.

## Description
This tool lists all available discussion categories for a GitHub repository or organisation. Categories are used to organize discussions into different topics.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | Repository owner |
| `repo` | string | No | Repository name. If not provided, discussion categories will be queried at the organisation level (defaults to `.github` repository) |

## Return Schema
Returns a JSON object with the following structure:

```json
{
  "categories": [
    {
      "id": "DIC_kwDOBm6k_c4COkK2",
      "name": "General"
    },
    {
      "id": "DIC_kwDOBm6k_c4COkK3",
      "name": "Ideas"
    },
    {
      "id": "DIC_kwDOBm6k_c4COkK4",
      "name": "Q&A"
    }
  ],
  "pageInfo": {
    "hasNextPage": false,
    "hasPreviousPage": false,
    "startCursor": "cursor_start",
    "endCursor": "cursor_end"
  },
  "totalCount": 3
}
```

## Examples

### List categories for a repository
```json
{
  "owner": "octocat",
  "repo": "Hello-World"
}
```

### List categories for an organisation
```json
{
  "owner": "github"
}
```

## Notes
- When `repo` is not provided, the tool queries discussion categories at the organisation level using the `.github` repository
- The category `id` values can be used with the `list_discussions` tool to filter discussions by category
- Returns up to 25 categories per request
- Tool is read-only and does not modify any data
- Categories include metadata like ID (for API usage) and human-readable name
