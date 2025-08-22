# enable_toolset

Enable one of the sets of tools the GitHub MCP server provides. Use get_toolset_tools and list_available_toolsets first to see what this will enable.

## Tool Schema

```json
{
  "name": "enable_toolset",
  "description": "Enable one of the sets of tools the GitHub MCP server provides, use get_toolset_tools and list_available_toolsets first to see what this will enable",
  "inputSchema": {
    "type": "object",
    "properties": {
      "toolset": {
        "type": "string",
        "description": "The name of the toolset to enable",
        "enum": []  // Populated dynamically from ToolsetGroup
      }
    },
    "required": ["toolset"]
  },
  "annotations": {
    "title": "Enable a toolset",
    "readOnlyHint": true
  }
}
```

## Parameters

- **toolset** (string, required): The name of the toolset to enable
  - Must be one of the available toolset names from the ToolsetGroup
  - Valid values are determined dynamically at runtime

## Description

This tool enables a specific toolset by name. When enabled, the toolset's tools become available for use. The tool validates that the requested toolset exists and handles cases where the toolset is already enabled.

## Behavior

1. Validates that the requested toolset exists
2. Checks if the toolset is already enabled
3. Enables the toolset by setting its `Enabled` property to `true`
4. Adds the toolset's active tools to the MCP server using `s.AddTools()`
5. Returns a confirmation message

## Response Formats

### Success (toolset enabled)
```
"Toolset {toolset_name} enabled"
```

### Already enabled
```
"Toolset {toolset_name} is already enabled"
```

### Error (toolset not found)
```json
{
  "error": "Toolset {toolset_name} not found"
}
```

## Implementation Details

- The tool uses the `ToolsetEnum()` helper to populate valid toolset names dynamically
- Tools are added globally to the server and affect all clients
- The tool is marked as read-only since it doesn't modify GitHub data
- The handler function requires a `toolset` parameter and returns appropriate error messages for invalid inputs

## Example Usage

Before using this tool, first call `list_available_toolsets` to see available options, then `get_toolset_tools` to understand what tools will be enabled:

```json
{
  "name": "enable_toolset",
  "arguments": {
    "toolset": "repository_management"
  }
}
```

## Related Tools

- `list_available_toolsets`: Lists all available toolsets with their status
- `get_toolset_tools`: Shows all tools that would be enabled in a specific toolset
