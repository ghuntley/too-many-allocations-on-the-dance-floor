# create_issue

Create a new issue in a GitHub repository.

## Description

Creates a new issue with title, body, assignees, labels, milestone, and type.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✓ | Repository owner |
| `repo` | string | ✓ | Repository name |
| `title` | string | ✓ | Issue title |
| `body` | string |  | Issue body content |
| `assignees` | array[string] |  | Usernames to assign to this issue |
| `labels` | array[string] |  | Labels to apply to this issue |
| `milestone` | number |  | Milestone number |
| `type` | string |  | Type of this issue |

## Example Usage

```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "title": "Bug in login system",
  "body": "Users are unable to login with their credentials",
  "assignees": ["octocat", "collaborator"],
  "labels": ["bug", "urgent"],
  "milestone": 1,
  "type": "bug"
}
```

## Return Schema

Returns a JSON object representing the created GitHub issue with the following properties:

- `id`: Issue ID
- `number`: Issue number
- `title`: Issue title
- `body`: Issue body
- `state`: Issue state (open/closed)
- `user`: User who created the issue
- `assignees`: List of assigned users
- `labels`: List of applied labels
- `milestone`: Associated milestone
- `html_url`: URL to view the issue on GitHub
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Annotations

- **User Title**: Open new issue
- **Read-only**: false
- **Idempotent**: false
