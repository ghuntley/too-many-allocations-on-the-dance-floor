# browser_handle_dialog

Handle a dialog

## Description

Handles browser dialogs such as alert, confirm, and prompt dialogs.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `accept` | boolean | ✓ | Whether to accept the dialog (true) or dismiss it (false) |
| `promptText` | string |  | The text to enter in case of a prompt dialog |

## Example Usage

Accept an alert:
```json
{
  "accept": true
}
```

Handle a prompt dialog:
```json
{
  "accept": true,
  "promptText": "User input text"
}
```

Dismiss a confirm dialog:
```json
{
  "accept": false
}
```

## Return Schema

Returns confirmation that the dialog has been handled.

## Annotations

- **User Title**: Handle a dialog
- **Read-only**: false
- **Idempotent**: false
- **Type**: destructive
- **Capability**: core
- **Clears Modal State**: dialog
