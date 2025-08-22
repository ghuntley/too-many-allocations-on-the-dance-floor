# List Notifications

Lists all GitHub notifications for the authenticated user, including unread notifications, mentions, review requests, assignments, and updates on issues or pull requests.

## Description

Use this tool whenever the user asks what to work on next, requests a summary of their GitHub activity, wants to see pending reviews, or needs to check for new updates or tasks. This tool is the primary way to discover actionable items, reminders, and outstanding work on GitHub. Always call this tool when asked what to work on next, what is pending, or what needs attention in GitHub.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `filter` | string | No | Filter notifications to, use default unless specified. Options: `default`, `include_read_notifications`, `only_participating`. Read notifications are ones that have already been acknowledged by the user. Participating notifications are those that the user is directly involved in, such as issues or pull requests they have commented on or created. |
| `since` | string | No | Only show notifications updated after the given time (ISO 8601 format) |
| `before` | string | No | Only show notifications updated before the given time (ISO 8601 format) |
| `owner` | string | No | Optional repository owner. If provided with repo, only notifications for this repository are listed. |
| `repo` | string | No | Optional repository name. If provided with owner, only notifications for this repository are listed. |
| `page` | number | No | Page number for pagination (min 1) |
| `perPage` | number | No | Results per page for pagination (min 1, max 100) |

## Examples

### List all notifications
```json
{}
```

### List unread notifications only
```json
{
  "filter": "default"
}
```

### List notifications for a specific repository
```json
{
  "owner": "octocat",
  "repo": "Hello-World"
}
```

### List notifications with pagination
```json
{
  "page": 1,
  "perPage": 50
}
```

### List notifications since a specific time
```json
{
  "since": "2023-01-01T00:00:00Z"
}
```

## Return Schema

Returns an array of GitHub notification objects in JSON format. Each notification contains:

- `id`: Notification ID
- `unread`: Whether the notification is unread
- `reason`: Reason for the notification (e.g., "mention", "review_requested", "assign")
- `updated_at`: When the notification was last updated
- `last_read_at`: When the notification was last read (if applicable)
- `subject`: Object containing notification subject details
  - `title`: Title of the notification
  - `url`: API URL for the subject
  - `latest_comment_url`: URL for the latest comment
  - `type`: Type of subject (e.g., "Issue", "PullRequest")
- `repository`: Repository object containing repository details
  - `id`: Repository ID
  - `name`: Repository name
  - `full_name`: Full repository name (owner/repo)
  - `owner`: Repository owner object
  - `private`: Whether the repository is private
  - `html_url`: Repository URL

## Notes

- Read-only operation
- Requires GitHub authentication
- Results are returned in JSON format
- Supports pagination for large result sets
- Time parameters should be in RFC3339/ISO8601 format
