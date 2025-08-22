# confluence_get_labels

Get all labels associated with a specific Confluence page for categorization and organization.

## Parameters

- **page_id** (string): Confluence page ID (numeric ID, can be parsed from URL, e.g. from 'https://example.atlassian.net/wiki/spaces/TEAM/pages/123456789/Page+Title' -> '123456789')

## Returns

JSON string representing a list of label objects with the following properties:
- id: Label ID
- name: Label name/text
- prefix: Label prefix (typically "global")
- label: Full label identifier

## Examples

Get labels for a specific page:
```
confluence_get_labels("123456789")
```

Common use cases:
- Analyzing page categorization and tagging
- Building content taxonomies and organization systems  
- Finding related content based on shared labels
- Auditing labeling consistency across documentation
- Creating automated content classification workflows

## Tags

confluence, read

## Notes

- Returns both system and user-created labels
- Labels are used for page categorization and search
- Requires read permissions for the Confluence page
- Can be used with confluence_search to find pages with specific labels
