# browser_pdf_save

**Title:** Save as PDF

**Description:** Save page as PDF

**Parameters:**
- `filename` (string, optional): File name to save the pdf to. Defaults to `page-{timestamp}.pdf` if not specified.

**Read-only:** true

**Type:** readOnly

**Capability:** pdf

## Implementation Details

```typescript
const pdf = defineTabTool({
  capability: 'pdf',

  schema: {
    name: 'browser_pdf_save',
    title: 'Save as PDF',
    description: 'Save page as PDF',
    inputSchema: pdfSchema,
    type: 'readOnly',
  },

  handle: async (tab, params, response) => {
    const fileName = await tab.context.outputFile(params.filename ?? `page-${new Date().toISOString()}.pdf`);
    response.addCode(`await page.pdf(${javascript.formatObject({ path: fileName })});`);
    response.addResult(`Saved page as ${fileName}`);
    await tab.page.pdf({ path: fileName });
  },
});
```

Where `pdfSchema` is defined as:

```typescript
const pdfSchema = z.object({
  filename: z.string().optional().describe('File name to save the pdf to. Defaults to `page-{timestamp}.pdf` if not specified.'),
});
```

## Usage

This tool generates a PDF file of the current page. Key features:
- If no filename is provided, it automatically generates a filename using the format `page-{timestamp}.pdf`
- The PDF is saved to the configured output directory
- Returns the full path where the PDF was saved
- Marked as read-only since it doesn't modify page content, only exports it

The tool requires the 'pdf' capability to be enabled.

**Note:** This is a PDF generation tool that requires opt-in via `--caps=pdf` flag.
