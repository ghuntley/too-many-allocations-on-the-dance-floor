# get_progress_indicators

Retrieves the status of all running progress indicators in the JetBrains IDE editor.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of progress indicator objects, each containing:
- `id`: Progress indicator identifier
- `text`: Current progress text
- `fraction`: Progress completion fraction (0.0 to 1.0)
- `indeterminate`: Boolean indicating if progress is indeterminate
- `cancelled`: Boolean indicating if operation was cancelled

## Annotations

- **Tags**: ide, progress, monitoring
- **Read-only**: true
- **Idempotent**: true
