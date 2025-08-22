# confluence_update_page

Update an existing Confluence page.

## Parameters

- **page_id** (string): The ID of the page to update

- **title** (string): The new title of the page

- **content** (string): The new content of the page. Format depends on content_format parameter

- **is_minor_edit** (boolean, optional): Whether this is a minor edit. Default: false

- **version_comment** (string, optional): Optional comment for this version

- **parent_id** (string, optional): Optional the new parent page ID

- **content_format** (string, optional): The format of the content parameter. Options: 'markdown' (default), 'wiki', or 'storage'. Wiki format uses Confluence wiki markup syntax. Default: "markdown"

- **enable_heading_anchors** (boolean, optional): Whether to enable automatic heading anchor generation. Only applies when content_format is 'markdown'. Default: false

## Returns

JSON string representing the updated page object.

## Tags

confluence, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
