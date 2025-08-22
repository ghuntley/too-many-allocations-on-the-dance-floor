# Manage Repository Notification Subscription

Manage a repository notification subscription: ignore, watch, or delete repository notifications subscription for the provided repository.

## Description

Control your notification subscription to an entire repository. You can ignore all notifications from the repository, watch for all updates, or completely delete your repository subscription.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | **Yes** | The account owner of the repository |
| `repo` | string | **Yes** | The name of the repository |
| `action` | string | **Yes** | Action to perform. Options: `ignore`, `watch`, `delete` |

## Examples

### Ignore notifications from a repository
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "action": "ignore"
}
```

### Watch notifications from a repository
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "action": "watch"
}
```

### Delete repository notification subscription
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "action": "delete"
}
```

## Return Schema

### For ignore/watch actions
Returns the repository subscription object in JSON format:
```json
{
  "subscribed": true,
  "ignored": false,
  "reason": null,
  "created_at": "2023-12-01T10:00:00Z",
  "url": "https://api.github.com/repos/octocat/Hello-World/subscription",
  "repository_url": "https://api.github.com/repos/octocat/Hello-World"
}
```

### For delete action
Returns a success message in plain text format:
```
"Repository subscription deleted"
```

## Actions Explained

- **ignore**: Set repository subscription to ignored (you won't receive notifications for any activity in this repository)
  - Sets `ignored: true` in the repository subscription
- **watch**: Set repository subscription to watch (you will receive notifications for repository activity)
  - Sets `ignored: false` and `subscribed: true` in the repository subscription
- **delete**: Completely remove your subscription to this repository
  - Deletes the repository subscription entirely

## Notes

- Modifies repository-wide notification subscription settings
- Requires GitHub authentication
- Both `owner` and `repo` parameters are required
- Subscription changes affect all future notifications from the repository
- This is different from `manage_notification_subscription` which targets individual notification threads
- Delete action permanently removes your repository subscription and cannot be undone
- Repository subscription settings override individual thread subscriptions within that repository
