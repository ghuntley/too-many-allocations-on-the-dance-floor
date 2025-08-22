# reprioritize_sub_issue

Reprioritize a sub-issue to a different position in the parent issue's sub-issue list.

## Description

Changes the priority order of a sub-issue within its parent issue's sub-issue list by specifying where it should be positioned relative to other sub-issues.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✓ | Repository owner |
| `repo` | string | ✓ | Repository name |
| `issue_number` | number | ✓ | The number of the parent issue |
| `sub_issue_id` | number | ✓ | The ID of the sub-issue to reprioritize. ID is not the same as issue number |
| `after_id` | number |  | The ID of the sub-issue to be prioritized after (either after_id OR before_id should be specified) |
| `before_id` | number |  | The ID of the sub-issue to be prioritized before (either after_id OR before_id should be specified) |

## Example Usage

### Move sub-issue after another sub-issue
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 123,
  "sub_issue_id": 456789,
  "after_id": 789012
}
```

### Move sub-issue before another sub-issue
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 123,
  "sub_issue_id": 456789,
  "before_id": 789012
}
```

## Parameter Validation

- **Exactly one positioning parameter required**: Either `after_id` OR `before_id` must be specified, but not both
- **Issue IDs vs Issue Numbers**: All ID parameters (`sub_issue_id`, `after_id`, `before_id`) require GitHub issue IDs, not issue numbers

## Important Notes

- The `sub_issue_id`, `after_id`, and `before_id` parameters require **issue IDs**, not issue numbers
- Issue ID and issue number are different values in GitHub's API
- Only one positioning parameter (`after_id` or `before_id`) should be provided per request
- The operation changes the display order of sub-issues in the parent issue

## Return Schema

Returns a JSON object representing the reprioritized sub-issue with properties including:

- `id`: Sub-issue relationship ID
- `sub_issue_id`: The ID of the repositioned sub-issue
- `parent_issue_number`: The parent issue number
- Position information and metadata about the relationship

## Error Handling

Returns appropriate error responses for:
- Invalid parent issue number
- Invalid sub-issue IDs
- Permission errors
- Missing or conflicting positioning parameters
- Sub-issue relationship not found

Common validation errors:
- `"either after_id or before_id must be specified"` - When neither positioning parameter is provided
- `"only one of after_id or before_id should be specified, not both"` - When both parameters are provided

## Annotations

- **User Title**: Reprioritize sub-issue
- **Read-only**: false
- **Idempotent**: true

## HTTP Response Codes

- `200 OK`: Sub-issue successfully reprioritized
- `4xx`: Client error (invalid parameters, permissions, validation errors, etc.)
- `5xx`: Server error

## Use Cases

- Reorder sub-issues by priority
- Move completed sub-issues to the bottom of the list
- Organize sub-issues by complexity or dependency order
- Adjust task order based on team capacity and scheduling
