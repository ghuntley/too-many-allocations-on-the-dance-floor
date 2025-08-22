# execute_action_by_id

Executes the specified action in the JetBrains IDE editor using its action ID.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `action_id` | string | ✓ | The ID of the action to execute |

## Example Usage

```json
{
  "action_id": "Editor.Focus"
}
```

## Return Schema

Returns action execution result:
- `success`: Boolean indicating if action was executed successfully
- `message`: Status message or error description
- `result`: Any result data from the action

## Annotations

- **Tags**: ide, actions, execution
- **Read-only**: false
- **Idempotent**: false
