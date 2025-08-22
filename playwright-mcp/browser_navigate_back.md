# browser_navigate_back

Go back to the previous page

## Schema

```json
{
  "name": "browser_navigate_back",
  "title": "Go back",
  "description": "Go back to the previous page",
  "inputSchema": {
    "type": "object",
    "properties": {},
    "additionalProperties": false
  },
  "type": "readOnly"
}
```

## Implementation Details

- **Capability**: core
- **Tool Type**: Tab Tool (requires active browser tab)
- **Action Type**: readOnly
- **Includes Snapshot**: Yes (automatically captures page state after navigation)

## Generated Code Example

```javascript
await page.goBack();
```

## Usage

This tool navigates back to the previous page in the browser history, equivalent to clicking the browser's back button or pressing Alt+Left Arrow. It requires an active browser tab with navigation history.

The tool automatically captures a snapshot of the page after navigating back to show the current state. If there is no previous page in the history, the operation may have no effect or throw an error depending on the browser behavior.
