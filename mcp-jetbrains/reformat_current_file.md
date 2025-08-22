# reformat_current_file

Reformats the opened file in the JetBrains IDE editor.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns formatting result:
- `success`: Boolean indicating if reformatting was successful
- `file_path`: Path to the reformatted file
- `changes_made`: Boolean indicating if any changes were made
- `message`: Status message or error description

## Annotations

- **Tags**: formatting, editor
- **Read-only**: false
- **Idempotent**: true
