# browser_select_option

## Description
Select an option in a dropdown on a web page.

## Tool Schema
```json
{
  "name": "browser_select_option",
  "title": "Select option",
  "description": "Select an option in a dropdown",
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
      "values": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Array of values to select in the dropdown. This can be a single value or multiple values."
      }
    },
    "required": [
      "element",
      "ref", 
      "values"
    ]
  },
  "type": "destructive"
}
```

## Parameters

### Required Parameters
- **element** (string): Human-readable element description used to obtain permission to interact with the element
- **ref** (string): Exact target element reference from the page snapshot
- **values** (array of strings): Array of values to select in the dropdown. This can be a single value or multiple values.

### Optional Parameters
None.

## Example Usage
```json
{
  "element": "Country dropdown",
  "ref": "select[name='country']",
  "values": ["United States"]
}
```

## Return Schema
Returns a snapshot of the page after the option selection is complete. The tool generates Playwright code and executes the selection operation on the specified dropdown element.

## Error Handling
- Validates that all required parameters are provided
- Ensures the element reference exists and is accessible
- Handles cases where the dropdown values are not available
- Waits for completion before returning the snapshot
