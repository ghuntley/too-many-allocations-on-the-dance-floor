# get_commit

Get details for a commit from a GitHub repository.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✅ | Repository owner |
| `repo` | string | ✅ | Repository name |
| `sha` | string | ✅ | Commit SHA, branch name, or tag name |
| `page` | number | ❌ | Page number for pagination (min 1) |
| `perPage` | number | ❌ | Results per page for pagination (min 1, max 100) |

## Examples

### Get commit by SHA
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "abc123def456789"
}
```

### Get latest commit from branch
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "main"
}
```

### Get commit from tag
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "v18.0.0"
}
```

### Get commit with pagination for files
```json
{
  "owner": "facebook",
  "repo": "react",
  "sha": "abc123def456",
  "page": 1,
  "perPage": 50
}
```

## Return Schema

Returns detailed commit information including file changes:

```json
{
  "sha": "abc123def456",
  "node_id": "MDY6Q29tbWl0MTI5NjI2OTphYmMxMjNkZWY0NTY=",
  "url": "https://api.github.com/repos/owner/repo/commits/abc123",
  "html_url": "https://github.com/owner/repo/commit/abc123",
  "comments_url": "https://api.github.com/repos/owner/repo/commits/abc123/comments",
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
  ],
  "stats": {
    "total": 15,
    "additions": 10,
    "deletions": 5
  },
  "files": [
    {
      "sha": "file123abc",
      "filename": "src/component.js",
      "status": "modified",
      "additions": 8,
      "deletions": 3,
      "changes": 11,
      "blob_url": "https://github.com/owner/repo/blob/abc123/src/component.js",
      "raw_url": "https://github.com/owner/repo/raw/abc123/src/component.js",
      "contents_url": "https://api.github.com/repos/owner/repo/contents/src/component.js?ref=abc123",
      "patch": "@@ -10,7 +10,12 @@ function Component() {\n-  const [state, setState] = useState();\n+  const [state, setState] = useState(null);\n+  \n+  useEffect(() => {\n+    // Initialize state\n+  }, []);"
    },
    {
      "sha": "newfile456def",
      "filename": "tests/component.test.js",
      "status": "added",
      "additions": 25,
      "deletions": 0,
      "changes": 25,
      "blob_url": "https://github.com/owner/repo/blob/abc123/tests/component.test.js",
      "raw_url": "https://github.com/owner/repo/raw/abc123/tests/component.test.js",
      "contents_url": "https://api.github.com/repos/owner/repo/contents/tests/component.test.js?ref=abc123",
      "patch": "@@ -0,0 +1,25 @@\n+import { render } from '@testing-library/react';\n+import Component from '../src/component';\n+\n+test('renders component', () => {\n+  render(<Component />);\n+});"
    }
  ]
}
```

## File Status Values

Files in the commit can have the following status values:

- `added` - New file was created
- `modified` - Existing file was changed
- `removed` - File was deleted
- `renamed` - File was renamed (includes `previous_filename`)
- `copied` - File was copied from another file
- `changed` - File mode was changed
- `unchanged` - File content unchanged (rare)

## Notes

- This tool is read-only and does not modify any data
- Returns complete diff information for all files changed in the commit
- Includes statistics showing total additions, deletions, and changes
- Patch format follows unified diff format
- Large commits may have files paginated using `page` and `perPage` parameters
- Supports commit SHA, branch names, and tag names as identifiers
- Includes commit verification information when available
- File patches may be truncated for very large changes
