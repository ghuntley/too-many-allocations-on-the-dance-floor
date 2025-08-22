# browser_file_upload

Upload one or multiple files

## Description

Uploads files to the current web page through file input elements.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `paths` | array[string] | ✓ | The absolute paths to the files to upload. Can be a single file or multiple files. |

## Example Usage

Single file:
```json
{
  "paths": ["/path/to/document.pdf"]
}
```

Multiple files:
```json
{
  "paths": [
    "/path/to/image1.jpg",
    "/path/to/image2.png",
    "/path/to/document.pdf"
  ]
}
```

## Return Schema

Returns confirmation of the file upload operation.

## Annotations

- **User Title**: Upload files
- **Read-only**: false
- **Idempotent**: false
- **Type**: destructive
- **Capability**: core
- **Clears Modal State**: fileChooser
