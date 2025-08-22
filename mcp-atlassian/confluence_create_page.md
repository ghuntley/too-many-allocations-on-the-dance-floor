# confluence_create_page

Create a new Confluence page.

## Parameters

- **space_key** (string): The key of the space to create the page in (usually a short uppercase code like 'DEV', 'TEAM', or 'DOC')

- **title** (string): The title of the page

- **content** (string): The content of the page. Format depends on content_format parameter. Can be Markdown (default), wiki markup, or storage format

- **parent_id** (string, optional): Parent page ID. If provided, this page will be created as a child of the specified page

- **content_format** (string, optional): The format of the content parameter. Options: 'markdown' (default), 'wiki', or 'storage'. Wiki format uses Confluence wiki markup syntax. Default: "markdown"

- **enable_heading_anchors** (boolean, optional): Whether to enable automatic heading anchor generation. Only applies when content_format is 'markdown'. Default: false

## Returns

JSON string representing the created page object.

## Tags

confluence, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
