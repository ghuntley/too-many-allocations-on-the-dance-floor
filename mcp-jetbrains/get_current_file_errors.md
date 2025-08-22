# get_current_file_errors

Analyzes the currently open file in the editor for errors and warnings using IntelliJ's inspections.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of error/warning objects, each containing:
- `severity`: Error severity level (ERROR, WARNING, WEAK_WARNING, INFO)
- `message`: Error or warning message
- `line`: Line number where the issue occurs
- `column`: Column number where the issue occurs
- `description`: Detailed description of the issue
- `quickfixes`: Array of available quick fixes

## Annotations

- **Tags**: analysis, errors, inspections
- **Read-only**: true
- **Idempotent**: true
