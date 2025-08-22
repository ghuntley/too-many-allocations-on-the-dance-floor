# open_file_in_editor

Opens the specified file in the JetBrains IDE editor.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | string | ✓ | The path to the file to open |

## Example Usage

```json
{
  "file_path": "README.md"
}
```

## Return Schema

Returns file opening result:
- `success`: Boolean indicating if file was opened successfully
- `path`: Path to the opened file
- `message`: Status message or error description
- `tab_index`: Index of the editor tab

## Annotations

- **Tags**: navigation, editor
- **Read-only**: false
- **Idempotent**: true
