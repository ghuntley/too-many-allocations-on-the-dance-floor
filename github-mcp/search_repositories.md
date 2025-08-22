# search_repositories

Find GitHub repositories by name, description, readme, topics, or other metadata. Perfect for discovering projects, finding examples, or locating specific repositories across GitHub.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `query` | string | ✅ | Repository search query. Examples: 'machine learning in:name stars:>1000 language:python', 'topic:react', 'user:facebook'. Supports advanced search syntax for precise filtering. |
| `page` | number | ❌ | Page number for pagination (min 1) |
| `perPage` | number | ❌ | Results per page for pagination (min 1, max 100) |

## Examples

### Basic repository search
```json
{
  "query": "react"
}
```

### Advanced search with filters
```json
{
  "query": "machine learning in:name stars:>1000 language:python"
}
```

### Search by topic
```json
{
  "query": "topic:react"
}
```

### Search user repositories
```json
{
  "query": "user:facebook"
}
```

### Search with pagination
```json
{
  "query": "javascript framework",
  "page": 2,
  "perPage": 50
}
```

## Return Schema

Returns GitHub's RepositoriesSearchResult containing:

```json
{
  "total_count": 123456,
  "incomplete_results": false,
  "items": [
    {
      "id": 123456789,
      "name": "repository-name",
      "full_name": "owner/repository-name",
      "owner": {
        "login": "owner",
        "id": 123456,
        "avatar_url": "https://avatars.githubusercontent.com/u/123456?v=4",
        "type": "User"
      },
      "description": "A description of the repository",
      "homepage": "https://example.com",
      "html_url": "https://github.com/owner/repository-name",
      "clone_url": "https://github.com/owner/repository-name.git",
      "language": "JavaScript",
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-12-01T00:00:00Z",
      "stargazers_count": 1234,
      "forks_count": 567,
      "open_issues_count": 89,
      "topics": ["react", "javascript", "frontend"],
      "visibility": "public",
      "default_branch": "main"
    }
  ]
}
```

## Notes

- This tool is read-only and does not modify any data
- Supports GitHub's advanced search syntax for precise filtering
- Results are paginated with a default page size
- Search covers repository name, description, readme content, and topics
- Can search across all of GitHub or filter by user/organization
