# browser_drag

Perform drag and drop between two elements

## Description

Performs a drag and drop operation from a source element to a target element on the current web page.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `startElement` | string | ✓ | Human-readable source element description used to obtain the permission to interact with the element |
| `startRef` | string | ✓ | Exact source element reference from the page snapshot |
| `endElement` | string | ✓ | Human-readable target element description used to obtain the permission to interact with the element |
| `endRef` | string | ✓ | Exact target element reference from the page snapshot |

## Example Usage

```json
{
  "startElement": "Draggable item",
  "startRef": ".draggable-item",
  "endElement": "Drop target area",
  "endRef": ".drop-zone"
}
```

## Return Schema

Returns the result of the drag and drop operation with any relevant page changes.

## Annotations

- **User Title**: Drag mouse
- **Read-only**: false
- **Idempotent**: false
- **Type**: destructive
- **Capability**: core
