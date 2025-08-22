# browser_snapshot

## Description
Capture accessibility snapshot of the current page, this is better than screenshot for understanding page content and performing actions.

## Tool Schema
```json
{
  "name": "browser_snapshot",
  "title": "Page snapshot", 
  "description": "Capture accessibility snapshot of the current page, this is better than screenshot",
  "inputSchema": {
    "type": "object",
    "properties": {}
  },
  "type": "readOnly"
}
```

## Parameters

### Required Parameters
None.

### Optional Parameters
None.

## Example Usage
```json
{}
```

## Return Schema
Returns an accessibility snapshot of the current page as a structured representation that includes:
- Accessible elements with their roles and descriptions
- Text content that is readable by screen readers
- Interactive elements and their states
- Page structure and hierarchy

This snapshot format is optimized for AI agents to understand page content and identify elements for interaction.

## Error Handling
- Ensures a browser tab is available before capturing the snapshot
- Handles cases where the page is not fully loaded
- Returns comprehensive accessibility tree information for analysis
