# confluence_get_page_children

Get child pages of a specific Confluence page.

## Parameters

- **parent_id** (string): The ID of the parent page whose children you want to retrieve

- **expand** (string, optional): Fields to expand in the response (e.g., 'version', 'body.storage'). Default: "version"

- **limit** (integer, optional): Maximum number of child pages to return (1-50). Default: 25

- **include_content** (boolean, optional): Whether to include the page content in the response. Default: false

- **convert_to_markdown** (boolean, optional): Whether to convert page content to markdown (true) or keep it in raw HTML format (false). Only relevant if include_content is true. Default: true

- **start** (integer, optional): Starting index for pagination (0-based). Default: 0

## Returns

JSON string representing a list of child page objects.

## Tags

confluence, read
