# browser_mouse_click_xy

**Title:** Click

**Description:** Click left mouse button at a given position

**Parameters:**
- `element` (string): Human-readable element description used to obtain permission to interact with the element
- `x` (number): X coordinate
- `y` (number): Y coordinate

**Read-only:** false

**Type:** destructive

**Capability:** vision

## Implementation Details

```typescript
const mouseClick = defineTabTool({
  capability: 'vision',
  schema: {
    name: 'browser_mouse_click_xy',
    title: 'Click',
    description: 'Click left mouse button at a given position',
    inputSchema: elementSchema.extend({
      x: z.number().describe('X coordinate'),
      y: z.number().describe('Y coordinate'),
    }),
    type: 'destructive',
  },

  handle: async (tab, params, response) => {
    response.setIncludeSnapshot();

    response.addCode(`// Click mouse at coordinates (${params.x}, ${params.y})`);
    response.addCode(`await page.mouse.move(${params.x}, ${params.y});`);
    response.addCode(`await page.mouse.down();`);
    response.addCode(`await page.mouse.up();`);

    await tab.waitForCompletion(async () => {
      await tab.page.mouse.move(params.x, params.y);
      await tab.page.mouse.down();
      await tab.page.mouse.up();
    });
  },
});
```

## Usage

This tool performs a left mouse button click at the specified coordinates. It:
1. Moves the mouse to the specified (x, y) position
2. Presses the mouse button down
3. Releases the mouse button up

The tool requires the 'vision' capability to be enabled and includes a snapshot in the response to show the result of the click action.

**Note:** This is a coordinate-based interaction tool that requires opt-in via `--caps=vision` flag.
