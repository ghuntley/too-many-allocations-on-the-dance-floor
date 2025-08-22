# run_configuration

Runs a specific run configuration in the current project and waits up to 120 seconds for it to finish.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `configuration_name` | string | ✓ | The name of the run configuration to execute |

## Example Usage

```json
{
  "configuration_name": "MyApplication"
}
```

## Return Schema

Returns execution result with:
- `exit_code`: Process exit code
- `output`: Standard output
- `error`: Standard error output
- `duration`: Execution time in milliseconds

## Annotations

- **Tags**: project, execution
- **Read-only**: false
- **Idempotent**: false
