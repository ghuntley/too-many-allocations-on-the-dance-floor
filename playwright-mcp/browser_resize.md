# browser_resize

Resize the browser window

## Schema

```json
{
  "name": "browser_resize",
  "title": "Resize browser window",
  "description": "Resize the browser window",
  "inputSchema": {
    "type": "object",
    "properties": {
      "width": {
        "type": "number",
        "description": "Width of the browser window"
      },
      "height": {
        "type": "number",
        "description": "Height of the browser window"
      }
    },
    "required": ["width", "height"],
    "additionalProperties": false
  },
  "type": "readOnly"
}
```

## Implementation Details

- **Capability**: core
- **Tool Type**: Tab Tool (requires active browser tab)
- **Action Type**: readOnly
- **Includes Snapshot**: No

## Generated Code Example

```javascript
await page.setViewportSize({ width: 1280, height: 720 });
```

## Usage

This tool changes the size of the browser viewport to the specified width and height dimensions (in pixels). This is useful for:

- **Responsive design testing**: Testing how the page looks at different screen sizes
- **Mobile simulation**: Setting mobile device dimensions
- **Screenshots**: Ensuring consistent viewport size for captures
- **Layout testing**: Verifying responsive breakpoints

Common viewport sizes:
- Desktop: 1920x1080, 1366x768, 1280x720
- Tablet: 1024x768, 768x1024
- Mobile: 375x667 (iPhone), 360x640 (Android)

The resize affects the page layout and may trigger responsive design changes, media query updates, and element repositioning based on the new viewport dimensions.
