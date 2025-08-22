# list_available_toolsets

List all available toolsets this GitHub MCP server can offer, providing the enabled status of each. Use this when a task could be achieved with a GitHub tool and the currently available tools aren't enough. Call get_toolset_tools with these toolset names to discover specific tools you can call.

## Tool Schema

```json
{
  "name": "list_available_toolsets",
  "description": "List all available toolsets this GitHub MCP server can offer, providing the enabled status of each. Use this when a task could be achieved with a GitHub tool and the currently available tools aren't enough. Call get_toolset_tools with these toolset names to discover specific tools you can call",
  "inputSchema": {
    "type": "object",
    "properties": {},
    "required": []
  },
  "annotations": {
    "title": "List available toolsets",
    "readOnlyHint": true
  }
}
```

## Parameters

This tool requires no parameters.

## Description

This tool returns information about all available toolsets in the GitHub MCP server, including their names, descriptions, and current enabled status. It's designed to help users discover what toolsets are available before enabling them.

## Response Format

Returns a JSON array of toolset objects:

```json
[
  {
    "name": "toolset_name",
    "description": "Description of what this toolset provides",
    "can_enable": "true", 
    "currently_enabled": "true|false"
  }
]
```

### Response Fields

- **name** (string): The unique identifier for the toolset
- **description** (string): Human-readable description of the toolset's functionality
- **can_enable** (string): Always "true" - indicates the toolset can be enabled
- **currently_enabled** (string): "true" if the toolset is currently enabled, "false" otherwise

## Implementation Details

- The tool iterates through all toolsets in the ToolsetGroup
- Each toolset's enabled status is determined by checking the `Enabled` property
- Results are serialized to JSON for structured output
- The tool is marked as read-only since it only retrieves information

## Example Response

```json
[
  {
    "name": "repository_management",
    "description": "Tools for managing repositories, branches, and basic operations",
    "can_enable": "true",
    "currently_enabled": "false"
  },
  {
    "name": "issue_management", 
    "description": "Tools for creating, updating, and managing GitHub issues",
    "can_enable": "true",
    "currently_enabled": "true"
  },
  {
    "name": "pull_request_tools",
    "description": "Tools for working with pull requests and code reviews",
    "can_enable": "true",
    "currently_enabled": "false"
  }
]
```

## Usage Workflow

1. Call this tool to see all available toolsets
2. Review the descriptions to find toolsets relevant to your task
3. For toolsets of interest, call `get_toolset_tools` to see specific tools
4. Enable desired toolsets using `enable_toolset`

## Related Tools

- `enable_toolset`: Enable a specific toolset to make its tools available
- `get_toolset_tools`: View all tools available within a specific toolset
