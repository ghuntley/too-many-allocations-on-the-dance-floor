# update_issue

Update an existing issue in a GitHub repository.

## Description

Updates an existing issue with new title, body, state, labels, assignees, milestone, and/or type.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✓ | Repository owner |
| `repo` | string | ✓ | Repository name |
| `issue_number` | number | ✓ | Issue number to update |
| `title` | string |  | New title |
| `body` | string |  | New description |
| `state` | string |  | New state (open or closed) |
| `labels` | array[string] |  | New labels |
| `assignees` | array[string] |  | New assignees |
| `milestone` | number |  | New milestone number |
| `type` | string |  | New issue type |

## Example Usage

```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issue_number": 123,
  "title": "Updated bug report",
  "body": "Updated description with more details",
  "state": "closed",
  "labels": ["bug", "resolved"],
  "assignees": ["octocat"],
  "milestone": 2,
  "type": "bug"
}
```

## Return Schema

Returns a JSON object representing the updated GitHub issue with the following properties:

- `id`: Issue ID
- `number`: Issue number
- `title`: Updated issue title
- `body`: Updated issue body
- `state`: Updated issue state
- `user`: User who created the issue
- `assignees`: Updated list of assigned users
- `labels`: Updated list of applied labels
- `milestone`: Updated associated milestone
- `html_url`: URL to view the issue on GitHub
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Annotations

- **User Title**: Edit issue
- **Read-only**: false
- **Idempotent**: true
