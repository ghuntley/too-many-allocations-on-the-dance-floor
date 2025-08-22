# create_new_file_with_text

Creates a new file at the specified path within the project directory and populates it with the provided text.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | string | ✓ | The desired path for the new file |
| `text` | string | ✓ | The content to write into the new file |

## Example Usage

```json
{
  "file_path": "new_files/my_new_file.txt",
  "text": "This is the content of the new file."
}
```

## Return Schema

Returns file creation result:
- `success`: Boolean indicating if file was created successfully
- `path`: Full path to the created file
- `size`: Size of the created file in bytes
- `message`: Status message or error description

## Annotations

- **Tags**: files, creation
- **Read-only**: false
- **Idempotent**: false
