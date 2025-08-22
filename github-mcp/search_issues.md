# search_issues

Search for issues in GitHub repositories using issues search syntax already scoped to is:issue.

## Description

Search for issues across GitHub repositories using GitHub's powerful search syntax. The search is automatically scoped to `is:issue` so you don't need to include that in your query.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Search query using GitHub issues search syntax |
| `owner` | string | No | Optional repository owner. If provided with repo, only issues for this repository are listed |
| `repo` | string | No | Optional repository name. If provided with owner, only issues for this repository are listed |
| `sort` | string | No | Sort field by number of matches of categories, defaults to best match |
| `order` | string | No | Sort order (asc, desc) |
| `page` | number | No | Page number for pagination (min 1) |
| `perPage` | number | No | Results per page for pagination (min 1, max 100) |

## Sort Options

The `sort` parameter accepts the following values:
- `comments`
- `reactions`
- `reactions-+1`
- `reactions--1`
- `reactions-smile`
- `reactions-thinking_face`
- `reactions-heart`
- `reactions-tada`
- `interactions`
- `created`
- `updated`

## Order Options

The `order` parameter accepts:
- `asc` - Ascending order
- `desc` - Descending order

## Example Usage

### Basic search
```json
{
  "query": "bug label:critical"
}
```

### Repository-specific search
```json
{
  "query": "performance optimization",
  "owner": "facebook",
  "repo": "react",
  "sort": "updated",
  "order": "desc"
}
```

### Paginated search
```json
{
  "query": "documentation",
  "page": 2,
  "perPage": 50
}
```

## GitHub Search Syntax Examples

- `bug in:title` - Search for "bug" in issue titles
- `label:enhancement` - Issues with enhancement label
- `state:open` - Only open issues
- `assignee:username` - Issues assigned to specific user
- `created:2023-01-01..2023-12-31` - Issues created in date range
- `involves:username` - Issues involving specific user

## Return Schema

Returns a JSON object containing:
- Array of matching issues with full issue objects
- Search metadata (total count, search score)
- Pagination information

## Tool Properties

- **Title**: Search issues
- **Read-only**: Yes
- **Type**: READ operation

## Notes

- Search is automatically scoped to issues (`is:issue` is implied)
- Supports full GitHub search syntax
- Results are ranked by relevance when no sort specified
- Repository scope is optional - can search across all accessible repositories
