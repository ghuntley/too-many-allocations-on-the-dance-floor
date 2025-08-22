# Get Notification Details

Get detailed information for a specific GitHub notification.

## Description

Always call this tool when the user asks for details about a specific notification. If you don't know the ID, list notifications first.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `notificationID` | string | **Yes** | The ID of the notification |

## Examples

### Get details for a specific notification
```json
{
  "notificationID": "1234567890"
}
```

## Return Schema

Returns a detailed GitHub notification thread object in JSON format containing:

- `id`: Thread ID
- `repository`: Repository object with detailed repository information
  - `id`: Repository ID
  - `name`: Repository name
  - `full_name`: Full repository name (owner/repo)
  - `owner`: Repository owner object
  - `private`: Whether the repository is private
  - `html_url`: Repository URL
  - `description`: Repository description
  - `fork`: Whether the repository is a fork
  - `created_at`: Repository creation time
  - `updated_at`: Repository last update time
  - `pushed_at`: Repository last push time
  - `clone_url`: Repository clone URL
  - `size`: Repository size
  - `stargazers_count`: Number of stars
  - `watchers_count`: Number of watchers
  - `language`: Primary language
  - `forks_count`: Number of forks
  - `open_issues_count`: Number of open issues
  - `default_branch`: Default branch name
- `subject`: Subject object containing notification details
  - `title`: Title of the notification subject
  - `url`: API URL for the subject
  - `latest_comment_url`: URL for the latest comment
  - `type`: Type of subject (e.g., "Issue", "PullRequest")
- `reason`: Reason for the notification (e.g., "mention", "review_requested", "assign")
- `unread`: Whether the notification is unread
- `updated_at`: When the notification was last updated
- `last_read_at`: When the notification was last read (if applicable)
- `url`: API URL for the notification thread

## Notes

- Read-only operation
- Requires GitHub authentication
- Returns detailed information about a specific notification thread
- Use `list_notifications` first if you need to find notification IDs
