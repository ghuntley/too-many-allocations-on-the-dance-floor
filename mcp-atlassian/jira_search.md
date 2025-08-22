# jira_search

Search Jira issues using JQL (Jira Query Language).

## Parameters

- **jql** (string): JQL query string (Jira Query Language). Examples:
  - Find Epics: "issuetype = Epic AND project = PROJ"
  - Find issues in Epic: "parent = PROJ-123"
  - Find by status: "status = 'In Progress' AND project = PROJ"
  - Find by assignee: "assignee = currentUser()"
  - Find recently updated: "updated >= -7d AND project = PROJ"
  - Find by label: "labels = frontend AND project = PROJ"
  - Find by priority: "priority = High AND project = PROJ"

- **fields** (string, optional): Comma-separated fields to return in the results. Use '*all' for all fields, or specify individual fields like 'summary,status,assignee,priority'

- **limit** (integer, optional): Maximum number of results (1-50). Default: 10

- **start_at** (integer, optional): Starting index for pagination (0-based). Default: 0

- **projects_filter** (string, optional): Comma-separated list of project keys to filter results by. Overrides the environment variable JIRA_PROJECTS_FILTER if provided.

- **expand** (string, optional): Fields to expand. Examples: 'renderedFields', 'transitions', 'changelog'

## Returns

JSON string representing the search results including pagination info.

## Tags

jira, read
