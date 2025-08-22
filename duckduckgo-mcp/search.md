# search

Search DuckDuckGo and return formatted results with titles, URLs, and summaries. Provides web search capabilities with rate limiting and bot detection handling.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `query` | string | ✅ | The search query string. Examples: 'python tutorials', 'machine learning 2024', 'github actions documentation' |
| `max_results` | number | ❌ | Maximum number of results to return (default: 10) |

## Examples

### Basic search
```json
{
  "query": "python tutorials"
}
```

### Search with custom result limit
```json
{
  "query": "machine learning algorithms",
  "max_results": 5
}
```

### Technical documentation search
```json
{
  "query": "github actions workflow syntax"
}
```

### Current events search
```json
{
  "query": "latest AI developments 2024"
}
```

## Return Schema

Returns a formatted string containing search results:

```
Found 5 search results:

1. Python Tutorial - Learn Python Programming
   URL: https://www.python.org/about/gettingstarted/
   Summary: The official Python tutorial covering basic concepts, syntax, and examples for beginners.

2. Real Python - Python Tutorials
   URL: https://realpython.com/
   Summary: Comprehensive Python tutorials covering beginner to advanced topics with practical examples.

3. Python.org Beginner's Guide
   URL: https://wiki.python.org/moin/BeginnersGuide
   Summary: Community-maintained guide for Python beginners with links to tutorials and resources.
```

## Implementation Details

### Rate Limiting
- Implements rate limiting with 30 requests per minute maximum
- Uses datetime-based tracking with sliding window
- Automatically handles wait times when limit is exceeded

### Error Handling
- Handles HTTP timeouts (30 second limit)
- Manages HTTP errors and connection issues  
- Includes bot detection failure recovery
- Returns user-friendly error messages

### Result Processing
- Parses DuckDuckGo HTML response using BeautifulSoup
- Extracts title, URL, and snippet from each result
- Filters out advertisement results
- Cleans up DuckDuckGo redirect URLs
- Formats results in natural language for LLM consumption

### Search Features
- Uses POST request to DuckDuckGo HTML interface
- Includes realistic browser headers to avoid blocking
- Supports up to configurable maximum results
- Provides position numbering for results
- Handles empty result sets gracefully

## Notes

- This tool is read-only and does not modify any data
- Subject to DuckDuckGo's rate limits and bot detection
- May return fewer results than requested due to filtering
- Results include position numbering for reference
- Handles redirect URL cleanup automatically
- Returns formatted text suitable for LLM processing
