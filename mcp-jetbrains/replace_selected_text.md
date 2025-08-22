# replace_selected_text

Replaces the currently selected text in the active editor with the specified new text.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `new_text` | string | ✓ | The text to replace the selected text with |

## Example Usage

```json
{
  "new_text": "This is the new selected text."
}
```

## Return Schema

Returns replacement result:
- `success`: Boolean indicating if replacement was successful
- `original_text`: The text that was replaced
- `new_text`: The new text that was inserted
- `file_path`: Path to the file where replacement occurred

## Annotations

- **Tags**: editor, selection, text, modification
- **Read-only**: false
- **Idempotent**: false
