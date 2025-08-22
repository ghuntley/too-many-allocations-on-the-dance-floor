# list_directory_tree_in_folder

Provides a hierarchical tree view of the project directory structure, starting from the specified folder.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `folder_path` | string | ✓ | The path to the folder from which to start listing the directory tree |

## Example Usage

```json
{
  "folder_path": "src/main/java"
}
```

## Return Schema

Returns a hierarchical tree structure as a string showing:
- Directory names with indentation
- File names with indentation
- Nested structure representation

## Annotations

- **Tags**: navigation, files, directory
- **Read-only**: true
- **Idempotent**: true
