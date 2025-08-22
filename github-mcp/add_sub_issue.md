# add_sub_issue

Add a sub-issue to a parent issue in a GitHub repository.

## Description

Adds a sub-issue relationship between an existing issue and a parent issue. This creates a hierarchical structure where issues can have sub-issues for better organization and tracking.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✓ | Repository owner |
| `repo` | string | ✓ | Repository name |
| `issue_number` | number | ✓ | The number of the parent issue |
| `sub_issue_id` | number | ✓ | The ID of the sub-issue to add. ID is not the same as issue number |
| `replace_parent` | boolean |  | When true, replaces the sub-issue's current parent issue |

## Example Usage

```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 123,
  "sub_issue_id": 456789,
  "replace_parent": false
}
```

## Important Notes

- The `sub_issue_id` parameter requires the **issue ID**, not the issue number
- Issue ID and issue number are different values in GitHub's API
- Use the `replace_parent` flag to reassign a sub-issue from one parent to another

## Return Schema

Returns a JSON object representing the sub-issue relationship with properties including:

- `id`: Sub-issue relationship ID
- `sub_issue_id`: The ID of the sub-issue
- `parent_issue_number`: The parent issue number
- Metadata about the relationship creation

## Error Handling

Returns appropriate error responses for:
- Invalid parent issue number
- Invalid sub-issue ID
- Permission errors
- Sub-issue relationship conflicts

## Annotations

- **User Title**: Add sub-issue
- **Read-only**: false
- **Idempotent**: false

## HTTP Response Codes

- `201 Created`: Sub-issue successfully added
- `4xx`: Client error (invalid parameters, permissions, etc.)
- `5xx`: Server error
