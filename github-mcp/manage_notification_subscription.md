# Manage Notification Subscription

Manage a notification subscription: ignore, watch, or delete a notification thread subscription.

## Description

Control your subscription to a specific notification thread. You can ignore notifications from the thread, watch for updates, or completely delete your subscription.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `notificationID` | string | **Yes** | The ID of the notification thread |
| `action` | string | **Yes** | Action to perform. Options: `ignore`, `watch`, `delete` |

## Examples

### Ignore notifications from a thread
```json
{
  "notificationID": "1234567890",
  "action": "ignore"
}
```

### Watch notifications from a thread
```json
{
  "notificationID": "1234567890",
  "action": "watch"
}
```

### Delete notification subscription
```json
{
  "notificationID": "1234567890",
  "action": "delete"
}
```

## Return Schema

### For ignore/watch actions
Returns the subscription object in JSON format:
```json
{
  "subscribed": true,
  "ignored": false,
  "reason": null,
  "created_at": "2023-12-01T10:00:00Z",
  "url": "https://api.github.com/notifications/threads/1234567890/subscription",
  "thread_url": "https://api.github.com/notifications/threads/1234567890"
}
```

### For delete action
Returns a success message in plain text format:
```
"Notification subscription deleted"
```

## Actions Explained

- **ignore**: Set subscription to ignored (you won't receive notifications for this thread)
  - Sets `ignored: true` in the subscription
- **watch**: Set subscription to watch (you will receive notifications for this thread)
  - Sets `ignored: false` and `subscribed: true` in the subscription
- **delete**: Completely remove your subscription to this thread
  - Deletes the subscription entirely

## Notes

- Modifies notification subscription settings
- Requires GitHub authentication
- Use `list_notifications` to find notification IDs if needed
- The `notificationID` should be the thread ID from the notification
- Subscription changes affect future notifications for the specific thread
- Delete action permanently removes your subscription and cannot be undone
