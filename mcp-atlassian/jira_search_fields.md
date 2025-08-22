# jira_search_fields

Search Jira fields by keyword with fuzzy match.

## Parameters

- **keyword** (string, optional): Keyword for fuzzy search. If left empty, lists the first 'limit' available fields in their default order. Default: ""

- **limit** (integer, optional): Maximum number of results. Default: 10

- **refresh** (boolean, optional): Whether to force refresh the field list. Default: false

## Returns

JSON string representing a list of matching field definitions.

## Tags

jira, read
