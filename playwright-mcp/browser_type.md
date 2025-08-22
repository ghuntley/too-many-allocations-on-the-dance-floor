# browser_type

## Description
Type text into editable element on a web page.

## Tool Schema
```json
{
  "name": "browser_type",
  "title": "Type text",
  "description": "Type text into editable element",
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
      },
      "text": {
        "type": "string", 
        "description": "Text to type into the element"
      },
      "submit": {
        "type": "boolean",
        "description": "Whether to submit entered text (press Enter after)"
      },
      "slowly": {
        "type": "boolean",
        "description": "Whether to type one character at a time. Useful for triggering key handlers in the page. By default entire text is filled in at once."
      }
    },
    "required": [
      "element",
      "ref",
      "text"
    ]
  },
  "type": "destructive"
}
```

## Parameters

### Required Parameters
- **element** (string): Human-readable element description used to obtain permission to interact with the element
- **ref** (string): Exact target element reference from the page snapshot
- **text** (string): Text to type into the element

### Optional Parameters
- **submit** (boolean): Whether to submit entered text (press Enter after)
- **slowly** (boolean): Whether to type one character at a time. Useful for triggering key handlers in the page. By default entire text is filled in at once

## Example Usage
```json
{
  "element": "Search input field",
  "ref": "input[name='search']", 
  "text": "playwright automation",
  "submit": true
}
```

```json
{
  "element": "Username field",
  "ref": "input[id='username']",
  "text": "user@example.com",
  "slowly": true
}
```

## Return Schema
Returns a snapshot of the page after the text input operation is complete. The tool generates appropriate Playwright code based on the parameters:
- Uses `fill()` for fast text input by default
- Uses `pressSequentially()` when `slowly` is true
- Adds `press('Enter')` when `submit` is true

## Error Handling
- Validates that all required parameters are provided
- Ensures the element reference exists and is accessible
- Handles cases where the element is not editable
- Waits for completion of all typing operations before returning
- Includes page snapshot when using slow typing or submit functionality
