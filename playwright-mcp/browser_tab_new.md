# browser_tab_new

Open a new tab.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `url` | string | ❌ | The URL to navigate to in the new tab. If not provided, the new tab will be blank. |

## Examples

### Open a blank new tab
```json
{}
```

### Open a new tab with a specific URL
```json
{
  "url": "https://www.google.com"
}
```

### Open a new tab with a local development server
```json
{
  "url": "http://localhost:3000"
}
```

### Open a new tab with a GitHub repository
```json
{
  "url": "https://github.com/microsoft/playwright"
}
```

## Return Schema

Returns information about the newly created tab and a snapshot:

```json
{
  "newTab": {
    "index": 2,
    "title": "Google",
    "url": "https://www.google.com",
    "active": true
  },
  "snapshot": "base64-encoded-screenshot"
}
```

## Access Modes

- **Type**: `readOnly`
- **Capability**: `core-tabs`

## Notes

- Creates a new browser tab and automatically switches to it
- If no URL is provided, the tab opens with a blank page
- If a URL is provided, the new tab navigates to that URL
- The new tab becomes the active tab after creation
- Returns a snapshot of the browser state after the new tab is opened
- Tab indices are automatically assigned (incrementing from existing tabs)
