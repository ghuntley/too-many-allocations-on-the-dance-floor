# get_run_configurations

Returns a list of run configurations for the current project.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of run configuration objects, each containing:
- `name`: Configuration name
- `type`: Configuration type (e.g., Application, JUnit)
- `module`: Associated module
- `mainClass`: Main class for application configurations

## Annotations

- **Tags**: project, configuration
- **Read-only**: true
- **Idempotent**: true
