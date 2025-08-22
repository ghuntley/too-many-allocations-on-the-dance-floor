# confluence_search

Search Confluence content using simple terms or CQL.

## Parameters

- **query** (string): Search query - can be either a simple text (e.g. 'project documentation') or a CQL query string. Simple queries use 'siteSearch' by default, to mimic the WebUI search, with an automatic fallback to 'text' search if not supported. Examples of CQL:
  - Basic search: 'type=page AND space=DEV'
  - Personal space search: 'space="~username"' (note: personal space keys starting with ~ must be quoted)
  - Search by title: 'title~"Meeting Notes"'
  - Use siteSearch: 'siteSearch ~ "important concept"'
  - Use text search: 'text ~ "important concept"'
  - Recent content: 'created >= "2023-01-01"'
  - Content with specific label: 'label=documentation'
  - Recently modified content: 'lastModified > startOfMonth("-1M")'
  - Content modified this year: 'creator = currentUser() AND lastModified > startOfYear()'
  - Content you contributed to recently: 'contributor = currentUser() AND lastModified > startOfWeek()'
  - Content watched by user: 'watcher = "user@domain.com" AND type = page'
  - Exact phrase in content: 'text ~ "\\"Urgent Review Required\\"" AND label = "pending-approval"'
  - Title wildcards: 'title ~ "Minutes*" AND (space = "HR" OR space = "Marketing")'

- **limit** (integer, optional): Maximum number of results (1-50), default: 10
- **spaces_filter** (string, optional): Comma-separated list of space keys to filter results by. Overrides the environment variable CONFLUENCE_SPACES_FILTER if provided. Use empty string to disable filtering.

## Returns

JSON string representing a list of simplified Confluence page objects.

## Tags

confluence, read
