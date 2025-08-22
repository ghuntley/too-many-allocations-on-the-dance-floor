# browser_evaluate

Evaluate JavaScript expression on page or element

## Description

Executes JavaScript code in the context of the current page or on a specific element.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `function` | string | ✓ | JavaScript function code: `() => { /* code */ }` or `(element) => { /* code */ }` when element is provided |
| `element` | string |  | Human-readable element description used to obtain permission to interact with the element |
| `ref` | string |  | Exact target element reference from the page snapshot |

## Example Usage

```json
{
  "function": "() => { return document.title; }"
}
```

With element:
```json
{
  "function": "(element) => { return element.textContent; }",
  "element": "Main heading",
  "ref": "h1"
}
```

## Return Schema

Returns the result of the JavaScript evaluation.

## Annotations

- **User Title**: Evaluate JavaScript
- **Read-only**: false
- **Idempotent**: false
- **Type**: destructive
- **Capability**: core
