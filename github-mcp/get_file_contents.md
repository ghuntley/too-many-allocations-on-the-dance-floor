# get_file_contents

Get the contents of a file or directory from a GitHub repository.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✅ | Repository owner (username or organization) |
| `repo` | string | ✅ | Repository name |
| `path` | string | ❌ | Path to file/directory (directories must end with a slash '/') (default: "/") |
| `ref` | string | ❌ | Accepts optional git refs such as `refs/tags/{tag}`, `refs/heads/{branch}` or `refs/pull/{pr_number}/head` |
| `sha` | string | ❌ | Accepts optional commit SHA. If specified, it will be used instead of ref |

## Examples

### Get root directory contents
```json
{
  "owner": "facebook",
  "repo": "react"
}
```

### Get specific file contents
```json
{
  "owner": "facebook",
  "repo": "react",
  "path": "README.md"
}
```

### Get directory contents (note trailing slash)
```json
{
  "owner": "facebook",
  "repo": "react",
  "path": "packages/"
}
```

### Get file from specific branch
```json
{
  "owner": "facebook",
  "repo": "react",
  "path": "package.json",
  "ref": "refs/heads/main"
}
```

### Get file from specific tag
```json
{
  "owner": "facebook",
  "repo": "react",
  "path": "CHANGELOG.md",
  "ref": "refs/tags/v18.0.0"
}
```

### Get file from specific commit SHA
```json
{
  "owner": "facebook",
  "repo": "react",
  "path": "src/index.js",
  "sha": "abc123def456"
}
```

### Get file from pull request
```json
{
  "owner": "facebook",
  "repo": "react",
  "path": "src/component.js",
  "ref": "refs/pull/123/head"
}
```

## Return Schema

### For Files
Returns the file content with metadata:

```json
{
  "type": "file",
  "name": "README.md",
  "path": "README.md",
  "sha": "abc123def456",
  "size": 1234,
  "url": "https://api.github.com/repos/owner/repo/contents/README.md",
  "html_url": "https://github.com/owner/repo/blob/main/README.md",
  "git_url": "https://api.github.com/repos/owner/repo/git/blobs/abc123",
  "download_url": "https://raw.githubusercontent.com/owner/repo/main/README.md",
  "content": "base64-encoded-content",
  "encoding": "base64"
}
```

### For Directories
Returns an array of directory contents:

```json
[
  {
    "type": "file",
    "name": "file1.js",
    "path": "src/file1.js",
    "sha": "abc123",
    "size": 567,
    "url": "https://api.github.com/repos/owner/repo/contents/src/file1.js",
    "html_url": "https://github.com/owner/repo/blob/main/src/file1.js",
    "git_url": "https://api.github.com/repos/owner/repo/git/blobs/abc123",
    "download_url": "https://raw.githubusercontent.com/owner/repo/main/src/file1.js"
  },
  {
    "type": "dir",
    "name": "components",
    "path": "src/components",
    "sha": "def456",
    "size": 0,
    "url": "https://api.github.com/repos/owner/repo/contents/src/components",
    "html_url": "https://github.com/owner/repo/tree/main/src/components",
    "git_url": "https://api.github.com/repos/owner/repo/git/trees/def456"
  }
]
```

## Notes

- This tool is read-only and does not modify any data
- File contents are returned base64-encoded for binary safety
- Directory paths must end with a forward slash '/'
- When both `ref` and `sha` are provided, `sha` takes precedence
- Supports branches, tags, pull requests, and direct commit SHAs
- Large files may be truncated; use the `download_url` for complete content
