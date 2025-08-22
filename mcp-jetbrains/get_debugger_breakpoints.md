# get_debugger_breakpoints

Retrieves a list of all line breakpoints currently set in the project.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of breakpoint objects, each containing:
- `file_path`: Path to the file containing the breakpoint
- `line_number`: Line number of the breakpoint
- `enabled`: Boolean indicating if breakpoint is enabled
- `condition`: Optional breakpoint condition
- `log_expression`: Optional log expression

## Annotations

- **Tags**: debugging, breakpoints
- **Read-only**: true
- **Idempotent**: true
