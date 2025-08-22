# jira_get_issue

Get details of a specific Jira issue including its Epic links and relationship information.

## Parameters

- **issue_key** (string): Jira issue key (e.g., 'PROJ-123')

- **fields** (string, optional): Comma-separated list of fields to return (e.g., 'summary,status,customfield_10010'). You may also provide a single field as a string (e.g., 'duedate'). Use '*all' for all fields (including custom fields), or omit for essential fields only.

- **expand** (string, optional): Fields to expand. Examples: 'renderedFields' (for rendered content), 'transitions' (for available status transitions), 'changelog' (for history)

- **comment_limit** (integer, optional): Maximum number of comments to include (0 or null for no comments). Default: 10

- **properties** (string, optional): A comma-separated list of issue properties to return

- **update_history** (boolean, optional): Whether to update the issue view history for the requesting user. Default: true

## Returns

JSON string representing the Jira issue object.

## Tags

jira, read
