# jira_create_sprint

Create Jira sprint for a board.

## Parameters

- **board_id** (string): The id of board (e.g., '1000')
- **sprint_name** (string): Name of the sprint (e.g., 'Sprint 1')
- **start_date** (string): Start time for sprint (ISO 8601 format)
- **end_date** (string): End time for sprint (ISO 8601 format)
- **goal** (string, optional): Goal of the sprint

## Returns

JSON string representing the created sprint object.

## Tags

jira, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
