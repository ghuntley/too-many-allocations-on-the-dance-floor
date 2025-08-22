# get_open_in_editor_file_text

Retrieves the complete text content of the currently active file in the JetBrains IDE editor.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns the file content as:
- `text`: Complete text content of the currently active file
- `file_path`: Path to the file
- `lines`: Number of lines in the file
- `encoding`: File encoding

## Annotations

- **Tags**: editor, files, content
- **Read-only**: true
- **Idempotent**: true
