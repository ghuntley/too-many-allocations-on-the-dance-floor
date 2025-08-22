# get_all_open_file_texts

Returns text of all currently open files in the JetBrains IDE editor.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of file text objects, each containing:
- `file_path`: Path to the file
- `text`: Complete text content of the file
- `lines`: Number of lines in the file
- `tab_index`: Index of the editor tab

## Annotations

- **Tags**: editor, files, content
- **Read-only**: true
- **Idempotent**: true
