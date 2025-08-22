# get_open_in_editor_file_path

Retrieves the absolute path of the currently active file in the JetBrains IDE editor.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns the current file information:
- `path`: Absolute path to the currently active file
- `relative_path`: Path relative to project root
- `name`: File name
- `extension`: File extension

## Annotations

- **Tags**: navigation, editor, files
- **Read-only**: true
- **Idempotent**: true
