# find_commit_by_message

Searches the project history for commits matching the provided text or keywords.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `message` | string | ✓ | The text or keywords to search for in commit messages |

## Example Usage

```json
{
  "message": "fix: resolve login bug"
}
```

## Return Schema

Returns an array of matching commit objects, each containing:
- `hash`: Commit hash
- `message`: Full commit message
- `author`: Commit author information
- `date`: Commit date
- `files_changed`: Array of files modified in the commit
- `additions`: Number of lines added
- `deletions`: Number of lines deleted

## Annotations

- **Tags**: vcs, git, history, search
- **Read-only**: true
- **Idempotent**: true
