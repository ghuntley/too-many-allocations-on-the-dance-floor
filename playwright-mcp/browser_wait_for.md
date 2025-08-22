# browser_wait_for

## Description
Wait for text to appear or disappear or a specified time to pass on the current page.

## Tool Schema
```json
{
  "name": "browser_wait_for",
  "title": "Wait for",
  "description": "Wait for text to appear or disappear or a specified time to pass",
  "inputSchema": {
    "type": "object", 
    "properties": {
      "time": {
        "type": "number",
        "description": "The time to wait in seconds"
      },
      "text": {
        "type": "string",
        "description": "The text to wait for"
      },
      "textGone": {
        "type": "string", 
        "description": "The text to wait for to disappear"
      }
    }
  },
  "type": "readOnly"
}
```

## Parameters

### Required Parameters
At least one of the following must be provided:
- **time** (number): The time to wait in seconds
- **text** (string): The text to wait for to appear
- **textGone** (string): The text to wait for to disappear

### Optional Parameters
None, but at least one of the above parameters must be specified.

## Example Usage
```json
{
  "time": 3
}
```

```json
{
  "text": "Loading complete"
}
```

```json
{
  "textGone": "Loading..."
}
```

```json
{
  "text": "Success message",
  "time": 5
}
```

## Return Schema
Returns a result message indicating what was waited for and includes a page snapshot after the wait condition is met. The tool generates appropriate Playwright code:
- Uses `setTimeout()` for time-based waits (max 30 seconds)
- Uses `waitFor({ state: 'visible' })` for text appearance
- Uses `waitFor({ state: 'hidden' })` for text disappearance

## Error Handling
- Validates that at least one parameter (time, text, or textGone) is provided
- Limits time-based waits to a maximum of 30 seconds for safety
- Handles cases where text elements are not found on the page
- Uses `getByText().first()` to target the first matching text element
- Includes page snapshot in the response for verification
