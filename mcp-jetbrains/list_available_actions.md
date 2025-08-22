# list_available_actions

Lists all actions available in the editor of the JetBrains IDE.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns an array of action objects, each containing:
- `id`: Action identifier
- `text`: Display text
- `description`: Action description
- `shortcut`: Associated keyboard shortcut
- `group`: Action group/category

## Annotations

- **Tags**: ide, actions
- **Read-only**: true
- **Idempotent**: true
