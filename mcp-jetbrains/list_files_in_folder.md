# list_files_in_folder

Lists all files and directories in the specified project folder.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `folder_path` | string | ✓ | The path to the folder to list |

## Example Usage

```json
{
  "folder_path": "src/test/resources"
}
```

## Return Schema

Returns an array of file/directory objects, each containing:
- `name`: File or directory name
- `path`: Full path relative to project root
- `type`: Type indicator (file or directory)
- `size`: File size in bytes (for files)
- `modified`: Last modification timestamp

## Annotations

- **Tags**: navigation, files, directory
- **Read-only**: true
- **Idempotent**: true
