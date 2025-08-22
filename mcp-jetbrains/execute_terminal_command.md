# execute_terminal_command

Executes a specified shell command in the IDE's integrated terminal.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `command` | string | ✓ | The shell command to execute |

## Example Usage

```json
{
  "command": "ls -l"
}
```

## Return Schema

Returns command execution result:
- `success`: Boolean indicating if command executed successfully
- `command`: The command that was executed
- `output`: Standard output from the command
- `error`: Standard error output
- `exit_code`: Command exit code
- `duration`: Execution time in milliseconds

## Annotations

- **Tags**: terminal, execution, command
- **Read-only**: false
- **Idempotent**: false
