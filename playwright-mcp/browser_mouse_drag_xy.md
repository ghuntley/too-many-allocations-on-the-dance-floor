# browser_mouse_drag_xy

**Title:** Drag mouse

**Description:** Drag left mouse button to a given position

**Parameters:**
- `element` (string): Human-readable element description used to obtain permission to interact with the element
- `startX` (number): Start X coordinate
- `startY` (number): Start Y coordinate
- `endX` (number): End X coordinate
- `endY` (number): End Y coordinate

**Read-only:** false

**Type:** destructive

**Capability:** vision

## Implementation Details

```typescript
const mouseDrag = defineTabTool({
  capability: 'vision',
  schema: {
    name: 'browser_mouse_drag_xy',
    title: 'Drag mouse',
    description: 'Drag left mouse button to a given position',
    inputSchema: elementSchema.extend({
      startX: z.number().describe('Start X coordinate'),
      startY: z.number().describe('Start Y coordinate'),
      endX: z.number().describe('End X coordinate'),
      endY: z.number().describe('End Y coordinate'),
    }),
    type: 'destructive',
  },

  handle: async (tab, params, response) => {
    response.setIncludeSnapshot();

    response.addCode(`// Drag mouse from (${params.startX}, ${params.startY}) to (${params.endX}, ${params.endY})`);
    response.addCode(`await page.mouse.move(${params.startX}, ${params.startY});`);
    response.addCode(`await page.mouse.down();`);
    response.addCode(`await page.mouse.move(${params.endX}, ${params.endY});`);
    response.addCode(`await page.mouse.up();`);

    await tab.waitForCompletion(async () => {
      await tab.page.mouse.move(params.startX, params.startY);
      await tab.page.mouse.down();
      await tab.page.mouse.move(params.endX, params.endY);
      await tab.page.mouse.up();
    });
  },
});
```

## Usage

This tool performs a mouse drag operation from one coordinate to another. It:
1. Moves the mouse to the start position (startX, startY)
2. Presses the mouse button down
3. Moves the mouse to the end position (endX, endY) while holding the button
4. Releases the mouse button

This is useful for drag-and-drop operations, selecting text, or moving elements that support dragging.

The tool requires the 'vision' capability to be enabled and includes a snapshot in the response to show the result of the drag action.

**Note:** This is a coordinate-based interaction tool that requires opt-in via `--caps=vision` flag.
