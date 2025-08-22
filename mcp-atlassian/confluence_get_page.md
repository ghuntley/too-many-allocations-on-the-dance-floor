# confluence_get_page

Get content of a specific Confluence page by its ID, or by its title and space key.

## Parameters

- **page_id** (string, optional): Confluence page ID (numeric ID, can be found in the page URL). For example, in the URL 'https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title', the page ID is '123456789'. Provide this OR both 'title' and 'space_key'. If page_id is provided, title and space_key will be ignored.

- **title** (string, optional): The exact title of the Confluence page. Use this with 'space_key' if 'page_id' is not known.

- **space_key** (string, optional): The key of the Confluence space where the page resides (e.g., 'DEV', 'TEAM'). Required if using 'title'.

- **include_metadata** (boolean, optional): Whether to include page metadata such as creation date, last update, version, and labels. Default: true

- **convert_to_markdown** (boolean, optional): Whether to convert page to markdown (true) or keep it in raw HTML format (false). Raw HTML can reveal macros (like dates) not visible in markdown, but CAUTION: using HTML significantly increases token usage in AI responses. Default: true

## Returns

JSON string representing the page content and/or metadata, or an error if not found or parameters are invalid.

## Tags

confluence, read
