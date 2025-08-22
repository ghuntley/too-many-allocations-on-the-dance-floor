# fetch_content

Fetch and parse content from a webpage URL.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `url` | string | ✅ | The webpage URL to fetch content from |

## Examples

### Fetch content from a webpage
```json
{
  "url": "https://example.com/article"
}
```

### Fetch content from a documentation page
```json
{
  "url": "https://docs.example.com/getting-started"
}
```

### Fetch content from a blog post
```json
{
  "url": "https://blog.example.com/2024/01/15/new-features"
}
```

## Return Schema

Returns the parsed text content of the webpage as a string:

```
"This is the extracted text content from the webpage. 
Scripts, styles, navigation, headers, and footers are removed. 
The content is cleaned up and whitespace normalized.

If the content is longer than 8000 characters, it will be truncated 
with '... [content truncated]' appended."
```

## Notes

- This tool fetches webpage content and extracts readable text
- Removes script, style, nav, header, and footer elements for cleaner content
- Content is cleaned up with normalized whitespace
- Long content (>8000 characters) is automatically truncated
- Rate limited to 20 requests per minute
- Follows redirects automatically
- Returns error messages if the webpage cannot be accessed
- Uses a standard browser User-Agent for compatibility
- Timeout set to 30 seconds per request
