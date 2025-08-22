# confluence_search_user

Search Confluence users using CQL.

## Parameters

- **query** (string): Search query - a CQL query string for user search. Examples of CQL:
  - Basic user lookup by full name: 'user.fullname ~ "First Last"'
  
  Note: Special identifiers need proper quoting in CQL: personal space keys (e.g., "~username"), reserved words, numeric IDs, and identifiers with special characters.

- **limit** (integer, optional): Maximum number of results (1-50). Default: 10

## Returns

JSON string representing a list of simplified Confluence user search result objects.

## Tags

confluence, read
