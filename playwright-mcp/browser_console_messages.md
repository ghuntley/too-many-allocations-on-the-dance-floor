# browser_console_messages

Returns all console messages

## Description

Retrieves all console messages (logs, warnings, errors) from the current browser page.

## Parameters

This tool takes no parameters.

## Input Schema

```json
{
  "properties": {},
  "type": "object"
}
```

## Example Usage

```json
{}
```

## Return Schema

Returns an array of console messages with their types, timestamps, and content.

## Annotations

- **User Title**: Get console messages
- **Read-only**: true
- **Idempotent**: true
- **Type**: readOnly
- **Capability**: core
