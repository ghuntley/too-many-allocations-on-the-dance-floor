# get_project_problems

Retrieves all project problems (errors, warnings, etc.) detected in the project by IntelliJ's inspections.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of problem objects, each containing:
- `file_path`: Path to the file containing the problem
- `severity`: Problem severity level (ERROR, WARNING, WEAK_WARNING, INFO)
- `message`: Problem message
- `line`: Line number where the problem occurs
- `column`: Column number where the problem occurs
- `description`: Detailed description of the problem
- `inspection`: Name of the inspection that detected the problem

## Annotations

- **Tags**: analysis, errors, inspections, project
- **Read-only**: true
- **Idempotent**: true
