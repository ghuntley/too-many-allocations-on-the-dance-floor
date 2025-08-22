# find_files_by_name_substring

Searches the project for files with names containing the specified substring (case-insensitive).

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `name_substring` | string | ✓ | The substring to search for in file names |

## Example Usage

```json
{
  "name_substring": "config"
}
```

## Return Schema

Returns an array of matching file objects, each containing:
- `name`: File name
- `path`: Full path relative to project root
- `directory`: Parent directory path
- `extension`: File extension

## Annotations

- **Tags**: search, files, navigation
- **Read-only**: true
- **Idempotent**: true
