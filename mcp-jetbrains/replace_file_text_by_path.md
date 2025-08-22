# replace_file_text_by_path

Replaces the entire content of a specified file with new text, if the file is within the project.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | string | ✓ | The path to the file to replace |
| `new_text` | string | ✓ | The new text content for the file |

## Example Usage

```json
{
  "file_path": "data/sample.csv",
  "new_text": "header1,header2\nvalue1,value2"
}
```

## Return Schema

Returns replacement result:
- `success`: Boolean indicating if replacement was successful
- `file_path`: Path to the modified file
- `original_length`: Length of original content
- `new_length`: Length of new content
- `backup_created`: Boolean indicating if backup was created
- `message`: Status message or error description

## Annotations

- **Tags**: files, content, modification
- **Read-only**: false
- **Idempotent**: false
