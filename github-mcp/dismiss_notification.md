# Dismiss Notification

Dismiss a notification by marking it as read or done.

## Description

Mark a specific notification as either read or done to dismiss it from your notification list.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `threadID` | string | **Yes** | The ID of the notification thread |
| `state` | string | No | The new state of the notification. Options: `read`, `done` |

## Examples

### Mark notification as read
```json
{
  "threadID": "1234567890",
  "state": "read"
}
```

### Mark notification as done
```json
{
  "threadID": "1234567890",
  "state": "done"
}
```

### Dismiss notification (defaults to read)
```json
{
  "threadID": "1234567890"
}
```

## Return Schema

Returns a success message in plain text format:

```
"Notification marked as read"
```

or

```
"Notification marked as done"
```

## States Explained

- **read**: Marks the notification as read, but it may still appear in your notifications list
- **done**: Marks the notification as done/archived, removing it from your active notifications

## Notes

- Modifies notification state
- Requires GitHub authentication
- The `threadID` parameter expects the notification thread ID as a string
- For the "done" state, the API internally converts the string ID to an integer
- Returns HTTP 205 (Reset Content) or 200 (OK) on success
- Use `list_notifications` to find notification thread IDs if needed
