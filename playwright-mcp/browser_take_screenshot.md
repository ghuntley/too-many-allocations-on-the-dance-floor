# browser_take_screenshot

## Description
Take a screenshot of the current page. You can't perform actions based on the screenshot, use browser_snapshot for actions.

## Tool Schema
```json
{
  "name": "browser_take_screenshot",
  "title": "Take a screenshot",
  "description": "Take a screenshot of the current page. You can't perform actions based on the screenshot, use browser_snapshot for actions.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "type": {
        "type": "string",
        "enum": ["png", "jpeg"],
        "default": "png",
        "description": "Image format for the screenshot. Default is png."
      },
      "filename": {
        "type": "string",
        "description": "File name to save the screenshot to. Defaults to `page-{timestamp}.{png|jpeg}` if not specified."
      },
      "element": {
        "type": "string", 
        "description": "Human-readable element description used to obtain permission to screenshot the element. If not provided, the screenshot will be taken of viewport. If element is provided, ref must be provided too."
      },
      "ref": {
        "type": "string",
        "description": "Exact target element reference from the page snapshot. If not provided, the screenshot will be taken of viewport. If ref is provided, element must be provided too."
      },
      "fullPage": {
        "type": "boolean",
        "description": "When true, takes a screenshot of the full scrollable page, instead of the currently visible viewport. Cannot be used with element screenshots."
      }
    }
  },
  "type": "readOnly"
}
```

## Parameters

### Required Parameters
None.

### Optional Parameters
- **type** (string): Image format for the screenshot. Options: "png", "jpeg". Default is "png"
- **filename** (string): File name to save the screenshot to. Defaults to `page-{timestamp}.{png|jpeg}` if not specified
- **element** (string): Human-readable element description used to obtain permission to screenshot the element. If not provided, the screenshot will be taken of viewport. If element is provided, ref must be provided too
- **ref** (string): Exact target element reference from the page snapshot. If not provided, the screenshot will be taken of viewport. If ref is provided, element must be provided too  
- **fullPage** (boolean): When true, takes a screenshot of the full scrollable page, instead of the currently visible viewport. Cannot be used with element screenshots

## Example Usage
```json
{
  "type": "png",
  "filename": "homepage.png",
  "fullPage": true
}
```

```json
{
  "type": "jpeg", 
  "element": "Login form",
  "ref": "form[id='login-form']"
}
```

## Return Schema
Returns a result message indicating the screenshot was taken and saved. For viewport and element screenshots (not full page), also returns the screenshot image data that can be displayed inline.

## Error Handling
- Validates that both element and ref are provided together or neither
- Ensures fullPage cannot be used with element screenshots
- Handles file system errors when saving screenshots  
- Generates appropriate Playwright code for the screenshot operation
- Returns meaningful error messages for validation failures
