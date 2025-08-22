# reformat_file

Reformats a specified file in the JetBrains IDE.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | string | ✓ | The path to the file to reformat |

## Example Usage

```json
{
  "file_path": "src/utils/helpers.js"
}
```

## Return Schema

Returns formatting result:
- `success`: Boolean indicating if reformatting was successful
- `file_path`: Path to the reformatted file
- `changes_made`: Boolean indicating if any changes were made
- `message`: Status message or error description

## Annotations

- **Tags**: formatting, files
- **Read-only**: false
- **Idempotent**: true
