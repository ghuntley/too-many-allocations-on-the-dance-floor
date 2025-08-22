# browser_press_key

Press a key on the keyboard

## Schema

```json
{
  "name": "browser_press_key",
  "title": "Press a key",
  "description": "Press a key on the keyboard",
  "inputSchema": {
    "type": "object",
    "properties": {
      "key": {
        "type": "string",
        "description": "Name of the key to press or a character to generate, such as `ArrowLeft` or `a`"
      }
    },
    "required": ["key"],
    "additionalProperties": false
  },
  "type": "destructive"
}
```

## Implementation Details

- **Capability**: core
- **Tool Type**: Tab Tool (requires active browser tab)
- **Action Type**: destructive
- **Includes Snapshot**: Yes (automatically captures page state after key press)

## Generated Code Example

```javascript
// Press ArrowLeft
await page.keyboard.press('ArrowLeft');
```

## Usage

This tool simulates pressing a key on the keyboard. It can handle both:

- **Special keys**: ArrowLeft, ArrowRight, ArrowUp, ArrowDown, Enter, Escape, Tab, Backspace, Delete, Home, End, PageUp, PageDown, F1-F12, etc.
- **Character keys**: Any single character like 'a', 'A', '1', ' ' (space), etc.

Common use cases:
- Navigation (arrow keys, Tab, Enter)
- Text editing (Backspace, Delete)
- Form submission (Enter)
- Modal dismissal (Escape)
- Keyboard shortcuts (when combined with other tools)

The key press is sent to the currently focused element on the page. The tool automatically captures a page snapshot after the key press to show any resulting changes.
