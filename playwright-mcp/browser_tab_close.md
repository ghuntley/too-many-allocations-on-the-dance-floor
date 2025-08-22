# browser_tab_close

Close a tab.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `index` | number | ❌ | The index of the tab to close. Closes current tab if not provided. |

## Examples

### Close the current active tab
```json
{}
```

### Close a specific tab by index
```json
{
  "index": 0
}
```

### Close the second tab (index 1)
```json
{
  "index": 1
}
```

### Close the last tab (if you know it's index 3)
```json
{
  "index": 3
}
```

## Return Schema

Returns information about the remaining tabs and a snapshot:

```json
{
  "closedTab": {
    "index": 1,
    "wasActive": false
  },
  "remainingTabs": [
    {
      "index": 0,
      "title": "Google",
      "url": "https://www.google.com",
      "active": true
    }
  ],
  "snapshot": "base64-encoded-screenshot"
}
```

## Access Modes

- **Type**: `destructive`
- **Capability**: `core-tabs`

## Notes

- **This is a destructive operation** that permanently closes browser tabs
- If no index is specified, closes the currently active tab
- If an index is specified, closes the tab at that specific index
- Tab indices may change after closing a tab (remaining tabs get renumbered)
- Use `browser_tab_list` to see current tab indices before closing
- Returns a snapshot of the browser state after the tab is closed
- Cannot close the last remaining tab (browser must have at least one tab open)
- Closing the active tab will automatically switch to another available tab
