# get_project_dependencies

Gets a list of all dependencies defined in the project.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of dependency objects, each containing:
- `name`: Dependency name
- `version`: Dependency version
- `scope`: Dependency scope (compile, runtime, test, etc.)
- `group`: Group/organization identifier
- `module`: Associated module

## Annotations

- **Tags**: project, dependencies
- **Read-only**: true
- **Idempotent**: true
