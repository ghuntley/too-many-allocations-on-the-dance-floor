# get_discussion_comments

Get comments from a discussion.

## Description
This tool retrieves all comments from a specific GitHub discussion with support for cursor-based pagination.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | Repository owner |
| `repo` | string | Yes | Repository name |
| `discussionNumber` | number | Yes | Discussion number |
| `after` | string | No | Cursor for pagination - get items after this cursor |
| `perPage` | number | No | Number of items per page (default: 30, max: 100) |

## Return Schema
Returns a JSON object with the following structure:

```json
{
  "comments": [
    {
      "body": "Comment content in markdown format"
    }
  ],
  "pageInfo": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "startCursor": "cursor_start",
    "endCursor": "cursor_end"
  },
  "totalCount": 25
}
```

## Examples

### Get all comments from a discussion
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "discussionNumber": 123
}
```

### Get comments with pagination
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "discussionNumber": 123,
  "perPage": 10,
  "after": "cursor_value"
}
```

## Notes
- Default page size is 30 items when pagination parameters are not explicitly provided
- Comments are returned in chronological order
- Comment body content is in markdown format
- Uses GraphQL cursor-based pagination for efficient navigation through large comment threads
- Tool is read-only and does not modify any data
