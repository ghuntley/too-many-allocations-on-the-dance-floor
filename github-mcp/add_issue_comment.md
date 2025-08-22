# add_issue_comment

Add a comment to a specific issue in a GitHub repository.

## Description

Adds a comment with the specified content to an existing issue.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✓ | Repository owner |
| `repo` | string | ✓ | Repository name |
| `issue_number` | number | ✓ | Issue number to comment on |
| `body` | string | ✓ | Comment content |

## Example Usage

```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 123,
  "body": "Thanks for reporting this issue. We'll look into it soon."
}
```

## Return Schema

Returns a JSON object representing the created comment with the following properties:

- `id`: Comment ID
- `body`: Comment content
- `user`: User who created the comment
- `html_url`: URL to view the comment on GitHub
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Annotations

- **User Title**: Add comment to issue
- **Read-only**: false
- **Idempotent**: false
