# search_code

Fast and precise code search across ALL GitHub repositories using GitHub's native search engine. Best for finding exact symbols, functions, classes, or specific code patterns.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `query` | string | ✅ | Search query using GitHub's powerful code search syntax. Examples: 'content:Skill language:Java org:github', 'NOT is:archived language:Python OR language:go', 'repo:github/github-mcp-server'. Supports exact matching, language filters, path filters, and more. |
| `sort` | string | ❌ | Sort field ('indexed' only) |
| `order` | string | ❌ | Sort order for results. Allowed values: "asc", "desc" |
| `page` | number | ❌ | Page number for pagination (min 1) |
| `perPage` | number | ❌ | Results per page for pagination (min 1, max 100) |

## Examples

### Basic code search
```json
{
  "query": "function handleSubmit"
}
```

### Search in specific language
```json
{
  "query": "language:Python def __init__"
}
```

### Search in specific organization
```json
{
  "query": "content:useState org:facebook"
}
```

### Search in specific repository
```json
{
  "query": "repo:facebook/react useState"
}
```

### Complex search with multiple filters
```json
{
  "query": "language:JavaScript NOT is:archived in:file extension:js React.Component"
}
```

### Search with path filter
```json
{
  "query": "path:src filename:index.js import React"
}
```

### Search for specific file types
```json
{
  "query": "extension:md # Getting Started"
}
```

### Search with sorting
```json
{
  "query": "function authenticate",
  "sort": "indexed",
  "order": "desc"
}
```

### Search with pagination
```json
{
  "query": "class Component",
  "page": 2,
  "perPage": 50
}
```

## Return Schema

Returns GitHub's CodeSearchResult containing:

```json
{
  "total_count": 12345,
  "incomplete_results": false,
  "items": [
    {
      "name": "component.js",
      "path": "src/components/component.js",
      "sha": "abc123def456",
      "url": "https://api.github.com/repos/owner/repo/contents/src/components/component.js",
      "git_url": "https://api.github.com/repos/owner/repo/git/blobs/abc123",
      "html_url": "https://github.com/owner/repo/blob/main/src/components/component.js",
      "repository": {
        "id": 123456789,
        "name": "repo-name",
        "full_name": "owner/repo-name",
        "owner": {
          "login": "owner",
          "id": 123456,
          "avatar_url": "https://avatars.githubusercontent.com/u/123456?v=4",
          "type": "User"
        },
        "description": "Repository description",
        "homepage": "https://example.com",
        "html_url": "https://github.com/owner/repo-name",
        "language": "JavaScript",
        "created_at": "2023-01-01T00:00:00Z",
        "updated_at": "2023-12-01T00:00:00Z",
        "stargazers_count": 1234,
        "forks_count": 567,
        "open_issues_count": 89,
        "topics": ["react", "javascript"],
        "visibility": "public",
        "default_branch": "main"
      },
      "score": 1.0,
      "file_size": 2048,
      "language": "JavaScript",
      "last_modified_at": "2023-11-15T14:30:00Z",
      "line_numbers": [15, 23, 45],
      "text_matches": [
        {
          "object_url": "https://api.github.com/repos/owner/repo/contents/src/components/component.js",
          "object_type": "FileMatch",
          "property": "content",
          "fragment": "function handleSubmit(data) {\n  // Implementation here\n}",
          "matches": [
            {
              "text": "handleSubmit",
              "indices": [9, 21]
            }
          ]
        }
      ]
    }
  ]
}
```

## Search Syntax

GitHub's code search supports powerful syntax:

### Content Filters
- `content:className` - Search for specific content
- `"exact phrase"` - Search for exact phrases

### Language Filters
- `language:JavaScript` - Filter by programming language
- `language:Python OR language:Go` - Multiple languages

### Repository Filters
- `repo:owner/repo` - Search in specific repository
- `org:github` - Search in organization repositories
- `user:username` - Search in user repositories

### File Filters
- `filename:package.json` - Search specific filenames
- `extension:js` - Search files with specific extension
- `path:src/` - Search in specific paths
- `in:file` - Search only in file content (not path)

### Repository Metadata
- `is:public` - Public repositories only
- `is:private` - Private repositories only
- `NOT is:archived` - Exclude archived repositories
- `created:>=2023-01-01` - Repository creation date

### Operators
- `NOT` - Exclude terms
- `OR` - Alternative terms
- `AND` - Required terms (default)

## Notes

- This tool is read-only and does not modify any data
- Searches across all public GitHub repositories by default
- Results include code snippets with highlighted matches
- Search is limited to files under 384 KB
- Rate limits apply to code search API
- Text matches show context around found terms with indices
