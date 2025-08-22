# remove_sub_issue

Remove a sub-issue from a parent issue in a GitHub repository.

## Description

Removes the sub-issue relationship between a child issue and its parent issue, breaking the hierarchical connection while leaving both issues intact.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✓ | Repository owner |
| `repo` | string | ✓ | Repository name |
| `issue_number` | number | ✓ | The number of the parent issue |
| `sub_issue_id` | number | ✓ | The ID of the sub-issue to remove. ID is not the same as issue number |

## Example Usage

```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 123,
  "sub_issue_id": 456789
}
```

## Important Notes

- The `sub_issue_id` parameter requires the **issue ID**, not the issue number
- Issue ID and issue number are different values in GitHub's API
- This operation only removes the parent-child relationship; both issues remain open/intact
- Currently uses a direct HTTP DELETE request due to a bug in the go-github library (see [PR #3613](https://github.com/google/go-github/pull/3613))

## Return Schema

Returns a JSON object representing the removed sub-issue relationship with properties including:

- `id`: Sub-issue relationship ID that was removed
- `sub_issue_id`: The ID of the sub-issue
- `parent_issue_number`: The parent issue number
- Metadata about the relationship removal

## Error Handling

Returns appropriate error responses for:
- Invalid parent issue number
- Invalid sub-issue ID
- Permission errors
- Sub-issue relationship not found

## Annotations

- **User Title**: Remove sub-issue
- **Read-only**: false
- **Idempotent**: true

## HTTP Response Codes

- `200 OK`: Sub-issue successfully removed
- `4xx`: Client error (invalid parameters, permissions, relationship not found, etc.)
- `5xx`: Server error

## Implementation Notes

This tool currently uses the GitHub REST API directly instead of the go-github library due to a known issue. Once the library is fixed, the implementation will be updated to use the standard library method.
