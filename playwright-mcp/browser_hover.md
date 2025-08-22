# browser_hover

Hover over element on page

## Schema

```json
{
  "name": "browser_hover",
  "title": "Hover mouse",
  "description": "Hover over element on page",
  "inputSchema": {
    "type": "object",
    "properties": {
      "element": {
        "type": "string",
        "description": "Human-readable element description used to obtain permission to interact with the element"
      },
      "ref": {
        "type": "string", 
        "description": "Exact target element reference from the page snapshot"
      }
    },
    "required": ["element", "ref"],
    "additionalProperties": false
  },
  "type": "readOnly"
}
```

## Implementation Details

- **Capability**: core
- **Tool Type**: Tab Tool (requires active browser tab)
- **Action Type**: readOnly
- **Includes Snapshot**: Yes (automatically captures page state after hover)

## Generated Code Example

```javascript
await page.locator('[data-testid="button"]').hover();
```

## Usage

This tool hovers the mouse over a specified element on the current page. It requires both a human-readable description of the element and the exact reference from the page snapshot. The hover action may trigger visual changes, dropdowns, tooltips, or other interactive elements that respond to mouse hover events.

After hovering, the tool automatically captures a new snapshot of the page to show the results of the interaction.
