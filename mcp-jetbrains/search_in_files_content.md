# search_in_files_content

Searches for a text substring within all files in the project using IntelliJ's search engine.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `content` | string | ✓ | The text substring to search for |

## Example Usage

```json
{
  "content": "my_variable_name"
}
```

## Return Schema

Returns search results showing file paths and matching lines where the content was found.

## Annotations

- **Tags**: search, files
- **Read-only**: true
- **Idempotent**: true
