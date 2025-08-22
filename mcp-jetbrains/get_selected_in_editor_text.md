# get_selected_in_editor_text

Retrieves the currently selected text from the active editor in JetBrains IDE.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns selection information:
- `text`: Currently selected text
- `start_line`: Start line number of selection
- `start_column`: Start column number of selection
- `end_line`: End line number of selection
- `end_column`: End column number of selection
- `has_selection`: Boolean indicating if text is selected

## Annotations

- **Tags**: editor, selection, text
- **Read-only**: true
- **Idempotent**: true
