# get_terminal_text

Retrieves the current text content from the first active terminal in the IDE.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns terminal content:
- `text`: Current text content from the terminal
- `lines`: Array of terminal lines
- `cursor_position`: Current cursor position
- `active`: Boolean indicating if terminal is active

## Annotations

- **Tags**: terminal, output
- **Read-only**: true
- **Idempotent**: true
