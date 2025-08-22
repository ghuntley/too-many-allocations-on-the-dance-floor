# toggle_debugger_breakpoint

Toggles a debugger breakpoint at the specified line in a project file.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `file_path` | string | ✓ | The path to the file |
| `line_number` | integer | ✓ | The line number where the breakpoint should be toggled |

## Example Usage

```json
{
  "file_path": "src/main/java/com/example/MyClass.java",
  "line_number": 42
}
```

## Return Schema

Returns breakpoint toggle result:
- `success`: Boolean indicating if breakpoint was toggled successfully
- `active`: Boolean indicating if breakpoint is now active
- `file_path`: Path to the file
- `line_number`: Line number of the breakpoint

## Annotations

- **Tags**: debugging, breakpoints
- **Read-only**: false
- **Idempotent**: false
