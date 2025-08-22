# replace_current_file_text

Replaces the entire content of the currently active file in the JetBrains IDE with the specified new text.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `new_text` | string | ✓ | The new text content for the file |

## Example Usage

```json
{
  "new_text": "This is the entirely new content of the file."
}
```

## Return Schema

Returns replacement result:
- `success`: Boolean indicating if replacement was successful
- `file_path`: Path to the modified file
- `original_length`: Length of original content
- `new_length`: Length of new content
- `message`: Status message or error description

## Annotations

- **Tags**: editor, files, content, modification
- **Read-only**: false
- **Idempotent**: false
