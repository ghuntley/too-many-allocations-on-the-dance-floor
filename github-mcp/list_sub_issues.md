# list_sub_issues

List sub-issues for a specific issue in a GitHub repository.

## Description

Retrieve a list of sub-issues associated with a parent issue in a GitHub repository. Sub-issues are nested issues that help break down larger tasks into smaller, manageable components with hierarchical relationships.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | Repository owner |
| `repo` | string | Yes | Repository name |
| `issue_number` | number | Yes | Issue number (parent issue) |
| `page` | number | No | Page number for pagination (default: 1) |
| `per_page` | number | No | Number of results per page (max 100, default: 30) |

## Example Usage

### Get sub-issues for a parent issue
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 1347
}
```

### Paginated sub-issue listing
```json
{
  "owner": "microsoft",
  "repo": "vscode",
  "issue_number": 42,
  "page": 2,
  "per_page": 50
}
```

### Large task breakdown
```json
{
  "owner": "facebook",
  "repo": "react",
  "issue_number": 12345,
  "page": 1,
  "per_page": 100
}
```

## Return Schema

Returns a JSON array containing sub-issue objects. Each sub-issue object includes:

- **Issue properties**: All standard GitHub issue fields
  - id, number, title, body, state
  - user (author), assignees, labels
  - created_at, updated_at, closed_at
  - milestone, reactions, comments count
- **Sub-issue specific properties**:
  - parent_issue_id: Reference to parent issue
  - hierarchy_level: Nesting level (if applicable)
  - priority: Sub-issue priority within parent context

Example response structure:
```json
[
  {
    "id": 123456789,
    "number": 1348,
    "title": "Implement user authentication",
    "body": "This sub-issue covers the authentication logic...",
    "state": "open",
    "user": {
      "login": "developer1",
      "avatar_url": "https://github.com/images/developer1.jpg",
      "html_url": "https://github.com/developer1"
    },
    "assignees": [
      {
        "login": "developer2",
        "avatar_url": "https://github.com/images/developer2.jpg"
      }
    ],
    "labels": [
      {
        "name": "authentication",
        "color": "0052cc",
        "description": "Authentication related issues"
      }
    ],
    "created_at": "2023-01-15T10:30:00Z",
    "updated_at": "2023-01-16T14:20:00Z",
    "parent_issue_id": 1347,
    "hierarchy_level": 1,
    "priority": 1
  }
]
```

## Tool Properties

- **Title**: List sub-issues
- **Read-only**: Yes
- **Type**: READ operation

## Pagination

- Uses standard page-based pagination
- Default page size is 30 items
- Maximum page size is 100 items
- Page numbers start at 1
- Total count information may be included in response headers

## Notes

- Sub-issues maintain parent-child relationships for project organization
- Useful for breaking down large features or epics into manageable tasks
- Sub-issues can have their own assignees, labels, and milestones
- Parent issue must exist and be accessible
- Requires read access to the repository
- Returns empty array if no sub-issues exist for the specified parent issue

## Use Cases

- **Project Planning**: Break down large features into smaller tasks
- **Task Management**: Track progress on complex issues
- **Team Coordination**: Distribute work across team members
- **Progress Tracking**: Monitor completion of issue components
- **Dependency Management**: Understand task relationships

## Sub-Issue Hierarchy

- **Level 1**: Direct sub-issues of the parent issue
- **Level 2+**: Sub-issues can potentially have their own sub-issues (nested hierarchy)
- **Priority**: Sub-issues may be ordered by priority within their parent context

## Related Tools

- `add_sub_issue`: Create new sub-issues for a parent issue
- `remove_sub_issue`: Remove sub-issue relationships
- `get_issue`: Get details of parent or individual sub-issues
- `update_issue`: Modify sub-issue properties
- `reprioritize_sub_issue`: Change sub-issue ordering

## Error Handling

- Returns error if parent issue doesn't exist
- Returns error if repository is not accessible
- Returns error for invalid pagination parameters
- May return empty array if no sub-issues exist (not an error)
