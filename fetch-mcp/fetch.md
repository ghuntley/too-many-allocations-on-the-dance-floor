# fetch

Fetches a URL from the internet and extracts its contents as markdown.

## Description

Retrieves content from web pages and converts HTML to markdown for easier consumption by LLMs. The tool provides web content fetching capabilities, with options for content truncation, pagination, and raw HTML access.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | Yes | URL to fetch |
| `max_length` | number | No | Maximum number of characters to return (default: 5000, max: 1000000) |
| `start_index` | number | No | Start content from this character index, useful for pagination (default: 0) |
| `raw` | boolean | No | Get actual HTML content without markdown conversion (default: false) |

## Example Usage

### Basic fetch
```json
{
  "url": "https://example.com"
}
```

### Fetch with custom length
```json
{
  "url": "https://docs.example.com/api",
  "max_length": 10000
}
```

### Paginated fetch
```json
{
  "url": "https://blog.example.com/long-article",
  "start_index": 5000,
  "max_length": 5000
}
```

### Raw HTML fetch
```json
{
  "url": "https://example.com/structured-data",
  "raw": true
}
```

## Return Schema

Returns the fetched content as a string:
- By default, HTML is converted to simplified markdown
- With `raw: true`, returns actual HTML content
- Content is truncated based on `max_length` parameter
- Supports pagination via `start_index` for reading long pages in chunks

## Tool Properties

- **Title**: Fetch web content
- **Read-only**: Yes
- **Type**: READ operation
- **Internet access**: Yes

## Notes

- Respects robots.txt for autonomous requests (can be disabled)
- Uses appropriate User-Agent headers for model vs user-initiated requests
- Supports proxy configuration
- Can access local/internal IP addresses - use with caution for security
- Follows redirects automatically
- Content truncation allows for efficient processing of large pages
- Pagination support enables reading long content in manageable chunks
