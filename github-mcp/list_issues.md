# list_issues

List issues in a GitHub repository. For pagination, use the 'endCursor' from the previous response's 'pageInfo' in the 'after' parameter.

## Description

Retrieve a list of issues from a specific GitHub repository with support for filtering, sorting, and cursor-based pagination. This tool uses GraphQL for efficient data retrieval.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | Repository owner |
| `repo` | string | Yes | Repository name |
| `state` | string | No | Filter by state, by default both open and closed issues are returned when not provided |
| `labels` | array | No | Filter by labels (array of strings) |
| `orderBy` | string | No | Order issues by field. If provided, the 'direction' also needs to be provided |
| `direction` | string | No | Order direction. If provided, the 'orderBy' also needs to be provided |
| `since` | string | No | Filter by date (ISO 8601 timestamp) |
| `after` | string | No | Cursor for pagination. Use the endCursor from the previous page's PageInfo for GraphQL APIs |
| `perPage` | number | No | Results per page for pagination (min 1, max 100) |

## State Options

The `state` parameter accepts:
- `OPEN` - Only open issues
- `CLOSED` - Only closed issues
- If not provided, both open and closed issues are returned

## Order By Options

The `orderBy` parameter accepts:
- `CREATED_AT` - Order by creation date
- `UPDATED_AT` - Order by last update date
- `COMMENTS` - Order by number of comments

## Direction Options

The `direction` parameter accepts:
- `ASC` - Ascending order
- `DESC` - Descending order

## Example Usage

### Basic listing
```json
{
  "owner": "octocat",
  "repo": "Hello-World"
}
```

### Filter by state and labels
```json
{
  "owner": "microsoft",
  "repo": "vscode",
  "state": "OPEN",
  "labels": ["bug", "high-priority"]
}
```

### Ordered listing with pagination
```json
{
  "owner": "facebook",
  "repo": "react",
  "orderBy": "UPDATED_AT",
  "direction": "DESC",
  "perPage": 25
}
```

### Cursor-based pagination
```json
{
  "owner": "google",
  "repo": "material-design-icons",
  "after": "Y3Vyc29yOnYyOpK5MjAyMy0xMS0yOFQxNDozMDowMFrwgGVZ",
  "perPage": 50
}
```

### Filter by date range
```json
{
  "owner": "nodejs",
  "repo": "node",
  "since": "2023-01-01T00:00:00Z",
  "state": "CLOSED"
}
```

## Return Schema

Returns a JSON object containing:

```json
{
  "issues": [
    // Array of issue objects with full GitHub issue properties
  ],
  "pageInfo": {
    "hasNextPage": boolean,
    "hasPreviousPage": boolean,
    "startCursor": string,
    "endCursor": string
  },
  "totalCount": number
}
```

Each issue object includes:
- Issue metadata (id, number, title, state, body)
- User information (author, assignees)
- Labels and milestones
- Creation and update timestamps
- Comment count and other metrics

## Tool Properties

- **Title**: List issues
- **Read-only**: Yes
- **Type**: READ operation

## Pagination Notes

- This tool uses **cursor-based pagination** (GraphQL style)
- Use the `endCursor` from the previous response's `pageInfo` as the `after` parameter for the next page
- **Do not use** `page` parameter - this tool does not support offset-based pagination
- Default page size is 30 items if `perPage` is not specified
- Maximum page size is 100 items

## Performance Notes

- Uses GraphQL for efficient data retrieval
- Supports filtering at the API level to reduce data transfer
- Cursor-based pagination is more efficient for large result sets than offset-based pagination
