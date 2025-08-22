# browser_navigate

Navigate to a URL

## Schema

```json
{
  "name": "browser_navigate",
  "title": "Navigate to a URL",
  "description": "Navigate to a URL",
  "inputSchema": {
    "type": "object",
    "properties": {
      "url": {
        "type": "string",
        "description": "The URL to navigate to"
      }
    },
    "required": ["url"],
    "additionalProperties": false
  },
  "type": "destructive"
}
```

## Implementation Details

- **Capability**: core
- **Tool Type**: Context Tool (creates or uses browser tab)
- **Action Type**: destructive
- **Includes Snapshot**: Yes (automatically captures page state after navigation)

## Generated Code Example

```javascript
await page.goto('https://example.com');
```

## Usage

This tool navigates the browser to a specified URL. It can handle various URL formats including:
- Full URLs with protocol (https://example.com)
- URLs without protocol (will typically default to https://)
- Relative URLs (when navigating within the same domain)

The tool will ensure a browser tab is available, navigate to the specified URL, and automatically capture a snapshot of the loaded page. This is marked as a "destructive" action since it changes the current page context.
