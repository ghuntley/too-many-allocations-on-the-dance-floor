# Wait

Waits for the specified number of milliseconds.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `milliseconds` | integer | ✗ | The number of milliseconds to wait (default: 5000) |

## Example Usage

```json
{
  "milliseconds": 2000
}
```

## Return Schema

Returns wait completion status:
- `waited`: Number of milliseconds actually waited
- `completed`: Boolean indicating successful completion

## Annotations

- **Tags**: utility, timing
- **Read-only**: false
- **Idempotent**: false
