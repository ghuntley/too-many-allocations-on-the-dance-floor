# browser_click

Perform click on a web page

## Description

Clicks on an element on the current web page. Supports single and double clicks, and different mouse buttons.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `element` | string | ✓ | Human-readable element description used to obtain permission to interact with the element |
| `ref` | string | ✓ | Exact target element reference from the page snapshot |
| `doubleClick` | boolean |  | Whether to perform a double click instead of a single click |
| `button` | string |  | Button to click, defaults to left. Options: 'left', 'right', 'middle' |

## Example Usage

```json
{
  "element": "Submit button",
  "ref": "button[type='submit']",
  "doubleClick": false,
  "button": "left"
}
```

## Return Schema

Returns the result of the click operation with any relevant page changes or responses.

## Annotations

- **User Title**: Click
- **Read-only**: false
- **Idempotent**: false
- **Type**: destructive
- **Capability**: core
