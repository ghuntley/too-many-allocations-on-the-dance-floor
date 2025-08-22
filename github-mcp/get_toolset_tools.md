# get_toolset_tools

Lists all the capabilities that are enabled with the specified toolset. Use this to get clarity on whether enabling a toolset would help you to complete a task.

## Tool Schema

```json
{
  "name": "get_toolset_tools",
  "description": "Lists all the capabilities that are enabled with the specified toolset, use this to get clarity on whether enabling a toolset would help you to complete a task",
  "inputSchema": {
    "type": "object",
    "properties": {
      "toolset": {
        "type": "string",
        "description": "The name of the toolset you want to get the tools for",
        "enum": []  // Populated dynamically from ToolsetGroup
      }
    },
    "required": ["toolset"]
  },
  "annotations": {
    "title": "List all tools in a toolset", 
    "readOnlyHint": true
  }
}
```

## Parameters

- **toolset** (string, required): The name of the toolset you want to get the tools for
  - Must be one of the available toolset names from the ToolsetGroup
  - Valid values are determined dynamically at runtime

## Description

This tool provides detailed information about all tools that would become available when a specific toolset is enabled. It helps users understand exactly what capabilities they'll gain before enabling a toolset.

## Behavior

1. Validates that the requested toolset exists
2. Retrieves all available tools from the toolset (both read and write tools)
3. Returns structured information about each tool
4. Handles toolset not found errors appropriately

## Response Format

Returns a JSON array of tool objects:

```json
[
  {
    "name": "tool_name",
    "description": "Description of what this tool does",
    "can_enable": "true",
    "toolset": "toolset_name"
  }
]
```

### Response Fields

- **name** (string): The unique identifier for the tool
- **description** (string): Human-readable description of the tool's functionality  
- **can_enable** (string): Always "true" - indicates the tool can be enabled
- **toolset** (string): The name of the toolset containing this tool

## Error Handling

### Toolset not found
```json
{
  "error": "Toolset {toolset_name} not found"
}
```

## Implementation Details

- Uses `ToolsetEnum()` helper to populate valid toolset names dynamically
- Calls `GetAvailableTools()` on the toolset to retrieve all tools (read + write)
- Each tool's information is extracted from the MCP tool definition
- Results are serialized to JSON for structured output
- The tool is marked as read-only since it only retrieves information

## Example Response

```json
[
  {
    "name": "create_repository",
    "description": "Create a new GitHub repository with specified settings",
    "can_enable": "true", 
    "toolset": "repository_management"
  },
  {
    "name": "delete_repository",
    "description": "Delete an existing GitHub repository",
    "can_enable": "true",
    "toolset": "repository_management"
  },
  {
    "name": "list_repositories",
    "description": "List repositories for a user or organization",
    "can_enable": "true",
    "toolset": "repository_management"
  }
]
```

## Example Usage

```json
{
  "name": "get_toolset_tools",
  "arguments": {
    "toolset": "repository_management"
  }
}
```

## Usage Workflow

1. First call `list_available_toolsets` to see available toolset options
2. For toolsets of interest, call this tool to see specific capabilities
3. Review the tool descriptions to determine if they meet your needs  
4. Enable the toolset using `enable_toolset` if the tools are useful

## Related Tools

- `list_available_toolsets`: Lists all available toolsets with their status
- `enable_toolset`: Enable a specific toolset to make its tools available

## Toolset Structure

Tools are organized within Toolset objects that contain:
- **Read tools**: Tools marked with `ReadOnlyHint: true` that don't modify data
- **Write tools**: Tools that can modify GitHub data (only available if toolset isn't read-only)
- The `GetAvailableTools()` method returns both read and write tools for inspection
