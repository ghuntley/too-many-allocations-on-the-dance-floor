# browser_network_requests

Returns all network requests since loading the page

## Schema

```json
{
  "name": "browser_network_requests",
  "title": "List network requests",
  "description": "Returns all network requests since loading the page",
  "inputSchema": {
    "type": "object",
    "properties": {},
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

No code is generated for this tool as it's a monitoring/inspection operation.

## Usage

This tool retrieves and displays all network requests that have been made since the current page was loaded. It provides visibility into:

- HTTP requests (GET, POST, PUT, DELETE, etc.)
- Request URLs and methods
- Response status codes
- Request and response headers
- Request/response timing information

This is particularly useful for:
- Debugging network issues
- Understanding API calls made by a web application
- Monitoring resource loading
- Analyzing performance characteristics
- Inspecting AJAX/fetch requests

The tool returns detailed information about each request-response pair that has occurred during the current page session.
