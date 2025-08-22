# list_discussions

List discussions for a repository or organisation.

## Description
This tool allows you to list discussions from a GitHub repository or organisation. It supports filtering by category, ordering by creation/update time, and pagination using cursor-based navigation.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | Repository owner |
| `repo` | string | No | Repository name. If not provided, discussions will be queried at the organisation level (defaults to `.github` repository) |
| `category` | string | No | Optional filter by discussion category ID. If provided, only discussions with this category are listed |
| `orderBy` | string | No | Order discussions by field. Must be one of: `CREATED_AT`, `UPDATED_AT`. If provided, the 'direction' also needs to be provided |
| `direction` | string | No | Order direction. Must be one of: `ASC`, `DESC` |
| `after` | string | No | Cursor for pagination - get items after this cursor |
| `perPage` | number | No | Number of items per page (default: 30, max: 100) |

## Return Schema
Returns a JSON object with the following structure:

```json
{
  "discussions": [
    {
      "number": 123,
      "title": "Discussion Title",
      "htmlUrl": "https://github.com/owner/repo/discussions/123",
      "createdAt": "2023-01-01T00:00:00Z",
      "updatedAt": "2023-01-02T00:00:00Z",
      "user": {
        "login": "username"
      },
      "discussionCategory": {
        "name": "Category Name"
      }
    }
  ],
  "pageInfo": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "startCursor": "cursor_start",
    "endCursor": "cursor_end"
  },
  "totalCount": 150
}
```

## Examples

### List all discussions for a repository
```json
{
  "owner": "octocat",
  "repo": "Hello-World"
}
```

### List discussions with ordering
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "orderBy": "UPDATED_AT",
  "direction": "DESC"
}
```

### List discussions filtered by category
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "category": "DIC_kwDOBm6k_c4COkK2"
}
```

### List organisation discussions
```json
{
  "owner": "github"
}
```

### Paginated results
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "perPage": 10,
  "after": "cursor_value"
}
```

## Notes
- When `repo` is not provided, the tool queries discussions at the organisation level using the `.github` repository
- Both `orderBy` and `direction` must be provided together for ordering to take effect
- Uses GraphQL cursor-based pagination for efficient navigation through large result sets
- Tool is read-only and does not modify any data
