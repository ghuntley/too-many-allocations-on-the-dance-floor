# get_file_text_by_path

Retrieves the text content of a file using its path relative to the project root.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | string | ✓ | The path to the file |

## Example Usage

```json
{
  "file_path": "config/settings.json"
}
```

## Return Schema

Returns file content information:
- `text`: Complete text content of the file
- `file_path`: Path to the file
- `exists`: Boolean indicating if file exists
- `lines`: Number of lines in the file
- `encoding`: File encoding
- `size`: File size in bytes

## Annotations

- **Tags**: files, content
- **Read-only**: true
- **Idempotent**: true
