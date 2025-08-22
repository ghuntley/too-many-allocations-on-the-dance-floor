# replace_specific_text

Replaces specific text occurrences in a file with new text.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | string | ✓ | The path to the file |
| `old_text` | string | ✓ | The text to find and replace |
| `new_text` | string | ✓ | The text to replace with |

## Example Usage

```json
{
  "file_path": "src/main.py",
  "old_text": "old_value",
  "new_text": "new_value"
}
```

## Return Schema

Returns replacement result:
- `success`: Boolean indicating if replacement was successful
- `file_path`: Path to the modified file
- `occurrences_replaced`: Number of text occurrences replaced
- `changes_made`: Boolean indicating if any changes were made
- `message`: Status message or error description

## Annotations

- **Tags**: files, text, modification
- **Read-only**: false
- **Idempotent**: false
