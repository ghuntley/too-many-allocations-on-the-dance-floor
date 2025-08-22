# confluence_get_comments

Get comments for a specific Confluence page, including comment metadata and content.

## Parameters

- **page_id** (string): Confluence page ID (numeric ID, can be parsed from URL, e.g. from 'https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title' -> '123456789')

## Returns

JSON string representing a list of comment objects with the following properties:
- id: Comment ID
- author: User who created the comment
- created: Creation timestamp
- body: Comment content in storage format
- version: Comment version information

## Examples

Get comments for a specific page:
```
confluence_get_comments("123456789")
```

Common use cases:
- Reviewing feedback on documentation pages
- Extracting discussion threads for analysis
- Monitoring page engagement and collaboration
- Collecting community input on proposals

## Tags

confluence, read

## Notes

- Returns comments in chronological order (oldest first)
- Includes both top-level comments and replies
- Requires read permissions for the Confluence page
- Comment content is returned in Confluence storage format
