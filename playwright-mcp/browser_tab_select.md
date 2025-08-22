# browser_tab_select

Select a tab by index.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `index` | number | ✅ | The index of the tab to select |

## Examples

### Select the first tab (index 0)
```json
{
  "index": 0
}
```

### Select the second tab (index 1)
```json
{
  "index": 1
}
```

### Select the third tab (index 2)
```json
{
  "index": 2
}
```

## Return Schema

Returns a snapshot of the browser state after selecting the tab:

```json
{
  "selectedTab": {
    "index": 1,
    "title": "GitHub",
    "url": "https://github.com",
    "active": true
  },
  "snapshot": "base64-encoded-screenshot"
}
```

## Access Modes

- **Type**: `readOnly`
- **Capability**: `core-tabs`

## Notes

- Switches the browser focus to the specified tab by index
- Tab indices start from 0 (first tab is index 0, second tab is index 1, etc.)
- Use `browser_tab_list` to see all available tabs and their indices
- After selection, the tool includes a snapshot of the browser state
- This is considered a read-only operation as it doesn't modify page content
