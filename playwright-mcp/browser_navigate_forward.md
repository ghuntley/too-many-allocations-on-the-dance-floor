# browser_navigate_forward

Go forward to the next page

## Schema

```json
{
  "name": "browser_navigate_forward",
  "title": "Go forward",
  "description": "Go forward to the next page",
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
await page.goForward();
```

## Usage

This tool navigates forward to the next page in the browser history, equivalent to clicking the browser's forward button or pressing Alt+Right Arrow. It requires an active browser tab with forward navigation history (i.e., you must have previously navigated back to have pages to go forward to).

The tool automatically captures a snapshot of the page after navigating forward to show the current state. If there is no next page in the history, the operation may have no effect or throw an error depending on the browser behavior.
