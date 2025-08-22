# browser_mouse_move_xy

**Title:** Move mouse

**Description:** Move mouse to a given position

**Parameters:**
- `element` (string): Human-readable element description used to obtain permission to interact with the element
- `x` (number): X coordinate
- `y` (number): Y coordinate

**Read-only:** true

**Type:** readOnly

**Capability:** vision

## Implementation Details

```typescript
const mouseMove = defineTabTool({
  capability: 'vision',
  schema: {
    name: 'browser_mouse_move_xy',
    title: 'Move mouse',
    description: 'Move mouse to a given position',
    inputSchema: elementSchema.extend({
      x: z.number().describe('X coordinate'),
      y: z.number().describe('Y coordinate'),
    }),
    type: 'readOnly',
  },

  handle: async (tab, params, response) => {
    response.addCode(`// Move mouse to (${params.x}, ${params.y})`);
    response.addCode(`await page.mouse.move(${params.x}, ${params.y});`);

    await tab.waitForCompletion(async () => {
      await tab.page.mouse.move(params.x, params.y);
    });
  },
});
```

## Usage

This tool moves the mouse cursor to the specified coordinates without performing any click or other mouse actions. It simply repositions the mouse pointer.

This can be useful for:
- Hovering over elements to trigger hover effects
- Positioning the mouse before performing other actions
- Testing mouse-based interactions

The tool requires the 'vision' capability to be enabled. Unlike click and drag operations, this is marked as read-only since it doesn't modify page content.

**Note:** This is a coordinate-based interaction tool that requires opt-in via `--caps=vision` flag.
