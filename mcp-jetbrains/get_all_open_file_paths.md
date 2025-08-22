# get_all_open_file_paths

Returns the paths of all files open in the JetBrains IDE editor, relative to the project root.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of file path strings, each representing:
- File path relative to project root
- Currently open files in editor tabs

## Annotations

- **Tags**: navigation, editor, files
- **Read-only**: true
- **Idempotent**: true
