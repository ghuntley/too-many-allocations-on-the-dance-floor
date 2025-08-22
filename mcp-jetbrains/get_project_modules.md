# get_project_modules

Gets a list of all modules in the project with their dependencies.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of module objects, each containing:
- `name`: Module name
- `path`: Module file path
- `dependencies`: Array of dependent modules
- `sourceRoots`: Array of source root directories
- `testRoots`: Array of test root directories

## Annotations

- **Tags**: project, modules
- **Read-only**: true
- **Idempotent**: true
