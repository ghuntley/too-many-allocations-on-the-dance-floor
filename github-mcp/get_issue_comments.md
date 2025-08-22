# get_issue_comments

Get comments for a specific issue in a GitHub repository.

## Description

Retrieve all comments associated with a specific issue in a GitHub repository. Comments are returned in chronological order with full comment details including author information and timestamps.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | Repository owner |
| `repo` | string | Yes | Repository name |
| `issue_number` | number | Yes | Issue number |
| `page` | number | No | Page number for pagination (min 1) |
| `perPage` | number | No | Results per page for pagination (min 1, max 100) |

## Example Usage

### Get all comments for an issue
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 1347
}
```

### Paginated comment retrieval
```json
{
  "owner": "microsoft",
  "repo": "vscode",
  "issue_number": 42,
  "page": 2,
  "perPage": 25
}
```

### Large comment threads
```json
{
  "owner": "facebook",
  "repo": "react",
  "issue_number": 12345,
  "page": 1,
  "perPage": 100
}
```

## Return Schema

Returns a JSON array containing comment objects with the following properties:

- **id**: Comment ID
- **body**: Comment content (markdown)
- **user**: Author information
  - login, avatar_url, html_url, etc.
- **created_at**: Creation timestamp (ISO 8601)
- **updated_at**: Last update timestamp (ISO 8601)
- **html_url**: Web URL to the comment
- **issue_url**: URL to the parent issue
- **reactions**: Reaction counts and details
- **author_association**: Author's relationship to the repository

Example response structure:
```json
[
  {
    "id": 1,
    "body": "Me too",
    "user": {
      "login": "octocat",
      "avatar_url": "https://github.com/images/error/octocat_happy.gif",
      "html_url": "https://github.com/octocat"
    },
    "created_at": "2011-04-14T16:00:49Z",
    "updated_at": "2011-04-14T16:00:49Z",
    "html_url": "https://github.com/octocat/Hello-World/issues/1347#issuecomment-1",
    "reactions": {
      "total_count": 5,
      "+1": 3,
      "-1": 1,
      "laugh": 0,
      "hooray": 0,
      "confused": 0,
      "heart": 1,
      "rocket": 0,
      "eyes": 0
    },
    "author_association": "COLLABORATOR"
  }
]
```

## Tool Properties

- **Title**: Get issue comments
- **Read-only**: Yes
- **Type**: READ operation

## Pagination

- Uses standard page-based pagination
- Default page size varies (typically 30)
- Maximum page size is 100
- Page numbers start at 1
- Use GitHub's Link header in response for navigation

## Notes

- Comments are returned in chronological order (oldest first)
- Includes reactions and author association information
- Comment body contains markdown formatting
- Requires read access to the repository
- Issue must exist and be accessible
- Does not include the original issue body (only comments)

## Author Association Values

- `COLLABORATOR`: Repository collaborator
- `CONTRIBUTOR`: Previous contributor to the repository
- `FIRST_TIMER`: First-time contributor
- `FIRST_TIME_CONTRIBUTOR`: First-time contributor to the repository
- `MANNEQUIN`: User account has been replaced by a mannequin
- `MEMBER`: Organization member
- `NONE`: No association
- `OWNER`: Repository owner
