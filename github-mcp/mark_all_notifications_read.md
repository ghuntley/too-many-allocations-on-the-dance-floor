# Mark All Notifications Read

Mark all notifications as read for the authenticated user.

## Description

Mark all notifications as read, either globally for the user or for a specific repository when owner and repo parameters are provided.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `lastReadAt` | string | No | Describes the last point that notifications were checked (ISO 8601 format). Default: Now |
| `owner` | string | No | Optional repository owner. If provided with repo, only notifications for this repository are marked as read. |
| `repo` | string | No | Optional repository name. If provided with owner, only notifications for this repository are marked as read. |

## Examples

### Mark all notifications as read
```json
{}
```

### Mark all notifications as read with custom timestamp
```json
{
  "lastReadAt": "2023-12-01T10:00:00Z"
}
```

### Mark all notifications for a specific repository as read
```json
{
  "owner": "octocat",
  "repo": "Hello-World"
}
```

### Mark repository notifications as read with custom timestamp
```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "lastReadAt": "2023-12-01T10:00:00Z"
}
```

## Return Schema

Returns a success message in plain text format:

```
"All notifications marked as read"
```

## Behavior

- **Without owner/repo**: Marks all notifications for the authenticated user as read
- **With owner/repo**: Marks all notifications for the specific repository as read
- **lastReadAt parameter**: Controls the cutoff time for marking notifications as read
  - If not provided, uses the current time
  - Only notifications updated before this time will be marked as read
  - Must be in RFC3339/ISO8601 format (e.g., "2023-12-01T10:00:00Z")

## Notes

- Modifies notification state globally or for a repository
- Requires GitHub authentication
- Returns HTTP 205 (Reset Content) or 200 (OK) on success
- Time parameters should be in RFC3339/ISO8601 format
- Both owner and repo parameters must be provided together to target a specific repository
