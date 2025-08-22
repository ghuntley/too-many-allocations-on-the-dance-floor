# jira_get_board_issues

Get all issues linked to a specific board filtered by JQL.

## Parameters

- **board_id** (string): The id of the board (e.g., '1001')

- **jql** (string): JQL query string (Jira Query Language). Examples:
  - Find Epics: "issuetype = Epic AND project = PROJ"
  - Find issues in Epic: "parent = PROJ-123"
  - Find by status: "status = 'In Progress' AND project = PROJ"
  - Find by assignee: "assignee = currentUser()"
  - Find recently updated: "updated >= -7d AND project = PROJ"
  - Find by label: "labels = frontend AND project = PROJ"
  - Find by priority: "priority = High AND project = PROJ"

- **fields** (string, optional): Comma-separated fields to return in the results. Use '*all' for all fields, or specify individual fields like 'summary,status,assignee,priority'

- **start_at** (integer, optional): Starting index for pagination (0-based). Default: 0

- **limit** (integer, optional): Maximum number of results (1-50). Default: 10

- **expand** (string, optional): Optional fields to expand in the response (e.g., 'changelog'). Default: "version"

## Returns

JSON string representing the search results including pagination info.

## Tags

jira, read
