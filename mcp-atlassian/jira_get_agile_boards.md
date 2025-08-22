# jira_get_agile_boards

Get jira agile boards by name, project key, or type.

## Parameters

- **board_name** (string, optional): The name of board, support fuzzy search

- **project_key** (string, optional): Jira project key (e.g., 'PROJ-123')

- **board_type** (string, optional): The type of jira board (e.g., 'scrum', 'kanban')

- **start_at** (integer, optional): Starting index for pagination (0-based). Default: 0

- **limit** (integer, optional): Maximum number of results (1-50). Default: 10

## Returns

JSON string representing a list of board objects.

## Tags

jira, read
