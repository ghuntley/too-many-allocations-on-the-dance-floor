# browser_tab_list

List browser tabs.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| N/A | N/A | N/A | This tool takes no parameters |

## Examples

### List all open tabs
```json
{}
```

## Return Schema

Returns information about all open browser tabs:

```json
{
  "tabs": [
    {
      "index": 0,
      "title": "Google",
      "url": "https://www.google.com",
      "active": true
    },
    {
      "index": 1,
      "title": "GitHub",
      "url": "https://github.com",
      "active": false
    }
  ]
}
```

## Access Modes

- **Type**: `readOnly`
- **Capability**: `core-tabs`

## Notes

- Lists all currently open browser tabs with their index, title, URL, and active status
- The active tab is indicated by `"active": true`
- Tab indices start from 0 and are used for selecting or closing specific tabs
- This is a read-only operation that does not modify the browser state
