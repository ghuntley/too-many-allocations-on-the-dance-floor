# search_pull_requests

Search for pull requests in GitHub repositories using issues search syntax already scoped to is:pr

## Annotations
- **Title**: Search pull requests
- **Read Only**: true

## Input Schema

```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "Search query using GitHub pull request search syntax"
    },
    "owner": {
      "type": "string",
      "description": "Optional repository owner. If provided with repo, only pull requests for this repository are listed."
    },
    "repo": {
      "type": "string",
      "description": "Optional repository name. If provided with owner, only pull requests for this repository are listed."
    },
    "sort": {
      "type": "string",
      "description": "Sort field by number of matches of categories, defaults to best match",
      "enum": [
        "comments", 
        "reactions", 
        "reactions-+1", 
        "reactions--1", 
        "reactions-smile", 
        "reactions-thinking_face", 
        "reactions-heart", 
        "reactions-tada", 
        "interactions", 
        "created", 
        "updated"
      ]
    },
    "order": {
      "type": "string",
      "description": "Sort order",
      "enum": ["asc", "desc"]
    },
    "page": {
      "type": "number",
      "description": "Page number for pagination (min 1)",
      "minimum": 1
    },
    "perPage": {
      "type": "number",
      "description": "Results per page for pagination (min 1, max 100)",
      "minimum": 1,
      "maximum": 100
    }
  },
  "required": ["query"]
}
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| query | string | Yes | Search query using GitHub pull request search syntax |
| owner | string | No | Optional repository owner. If provided with repo, only pull requests for this repository are listed |
| repo | string | No | Optional repository name. If provided with owner, only pull requests for this repository are listed |
| sort | string | No | Sort field (comments, reactions, interactions, created, updated, etc.) |
| order | string | No | Sort order (asc, desc) |
| page | number | No | Page number for pagination (min 1) |
| perPage | number | No | Results per page for pagination (min 1, max 100) |

## Example Usage

### Search by author
```json
{
  "tool": "search_pull_requests",
  "arguments": {
    "query": "author:octocat"
  }
}
```

### Search in specific repository
```json
{
  "tool": "search_pull_requests",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "query": "bug fix"
  }
}
```

### Advanced search with filters
```json
{
  "tool": "search_pull_requests",
  "arguments": {
    "query": "author:octocat state:open label:bug",
    "sort": "updated",
    "order": "desc"
  }
}
```

### Search with review status
```json
{
  "tool": "search_pull_requests",
  "arguments": {
    "query": "review:approved merged:>=2024-01-01"
  }
}
```

## Search Query Syntax

The query parameter supports GitHub's search syntax for pull requests:

- **author:username** - Pull requests by a specific author
- **assignee:username** - Pull requests assigned to a user
- **mentions:username** - Pull requests mentioning a user
- **team:org/team** - Pull requests mentioning a team
- **state:open/closed/merged** - Filter by state
- **label:name** - Pull requests with specific labels
- **milestone:name** - Pull requests in a milestone
- **review:none/required/approved/changes_requested** - Filter by review status
- **reviewed-by:username** - Pull requests reviewed by a user
- **review-requested:username** - Pull requests with review requested from a user
- **head:branch** - Pull requests from a specific branch
- **base:branch** - Pull requests targeting a specific branch
- **language:name** - Pull requests in repositories with specific language
- **created:>=YYYY-MM-DD** - Pull requests created after a date
- **updated:>=YYYY-MM-DD** - Pull requests updated after a date
- **merged:>=YYYY-MM-DD** - Pull requests merged after a date
- **closed:>=YYYY-MM-DD** - Pull requests closed after a date

## Return Schema

Returns a search results object containing:
- **total_count**: Total number of matching pull requests
- **incomplete_results**: Boolean indicating if results are incomplete
- **items**: Array of pull request objects

Each pull request object in the items array contains:
- Pull request metadata (number, title, state, etc.)
- Author information
- Repository information
- Base and head branch details
- Labels and assignees
- Creation and update timestamps
- Score relevance for the search

Example response structure:
```json
{
  "total_count": 42,
  "incomplete_results": false,
  "items": [
    {
      "number": 1,
      "title": "Fix bug in authentication",
      "state": "open",
      "user": {
        "login": "octocat",
        "id": 1
      },
      "repository": {
        "name": "Hello-World",
        "full_name": "octocat/Hello-World"
      },
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-02T00:00:00Z"
    }
  ]
}
```

## Tool Implementation

This tool uses the GitHub REST API `GET /search/issues?q={query} is:pr` endpoint to search for pull requests. The search is automatically scoped to pull requests using the `is:pr` qualifier.
