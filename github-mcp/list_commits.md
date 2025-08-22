# list_commits

Get list of commits of a branch in a GitHub repository. Returns at least 30 results per page by default, but can return more if specified using the perPage parameter (up to 100).

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✅ | Repository owner |
| `repo` | string | ✅ | Repository name |
| `sha` | string | ❌ | Commit SHA, branch or tag name to list commits of. If not provided, uses the default branch of the repository. If a commit SHA is provided, will list commits up to that SHA. |
| `author` | string | ❌ | Author username or email address to filter commits by |
| `page` | number | ❌ | Page number for pagination (min 1) |
| `perPage` | number | ❌ | Results per page for pagination (min 1, max 100, default: 30) |

## Examples

### List commits from default branch
```json
{
  "owner": "facebook",
  "repo": "react"
}
```

### List commits from specific branch
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "main"
}
```

### List commits from specific tag
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "v18.0.0"
}
```

### Filter commits by author
```json
{
  "owner": "facebook",
  "repo": "react",
  "author": "gaearon"
}
```

### List commits with pagination
```json
{
  "owner": "facebook",
  "repo": "react",
  "page": 2,
  "perPage": 50
}
```

### List commits up to specific SHA
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "abc123def456789"
}
```

### Combined filtering
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "main",
  "author": "gaearon",
  "perPage": 10
}
```

## Return Schema

Returns an array of commit objects:

```json
[
  {
    "sha": "abc123def456",
    "node_id": "MDY6Q29tbWl0MTI5NjI2OTphYmMxMjNkZWY0NTY=",
    "commit": {
      "author": {
        "name": "Author Name",
        "email": "author@example.com",
        "date": "2023-12-01T10:30:00Z"
      },
      "committer": {
        "name": "Committer Name", 
        "email": "committer@example.com",
        "date": "2023-12-01T10:30:00Z"
      },
      "message": "Fix bug in component rendering\n\nThis commit addresses issue #123 by improving the state management.",
      "tree": {
        "sha": "def456abc789",
        "url": "https://api.github.com/repos/owner/repo/git/trees/def456"
      },
      "url": "https://api.github.com/repos/owner/repo/git/commits/abc123",
      "comment_count": 2,
      "verification": {
        "verified": true,
        "reason": "valid",
        "signature": "-----BEGIN PGP SIGNATURE-----...",
        "payload": "tree def456..."
      }
    },
    "url": "https://api.github.com/repos/owner/repo/commits/abc123",
    "html_url": "https://github.com/owner/repo/commit/abc123",
    "comments_url": "https://api.github.com/repos/owner/repo/commits/abc123/comments",
    "author": {
      "login": "username",
      "id": 123456,
      "node_id": "MDQ6VXNlcjEyMzQ1Ng==",
      "avatar_url": "https://avatars.githubusercontent.com/u/123456?v=4",
      "gravatar_id": "",
      "url": "https://api.github.com/users/username",
      "html_url": "https://github.com/username",
      "type": "User",
      "site_admin": false
    },
    "committer": {
      "login": "username",
      "id": 123456,
      "node_id": "MDQ6VXNlcjEyMzQ1Ng==",
      "avatar_url": "https://avatars.githubusercontent.com/u/123456?v=4",
      "gravatar_id": "",
      "url": "https://api.github.com/users/username",
      "html_url": "https://github.com/username",
      "type": "User",
      "site_admin": false
    },
    "parents": [
      {
        "sha": "parent123abc",
        "url": "https://api.github.com/repos/owner/repo/commits/parent123",
        "html_url": "https://github.com/owner/repo/commit/parent123"
      }
    ]
  }
]
```

## Notes

- This tool is read-only and does not modify any data
- Returns commits in reverse chronological order (newest first)
- Default page size is 30 commits, can be increased up to 100
- Author filtering works with both usernames and email addresses
- When `sha` parameter is a commit SHA, returns commits up to and including that commit
- When `sha` parameter is a branch/tag name, returns commits from that ref
- Commit verification information is included when available
