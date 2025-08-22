# jira_update_sprint

Update jira sprint.

## Parameters

- **sprint_id** (string): The id of sprint (e.g., '10001')
- **sprint_name** (string, optional): New name for the sprint
- **state** (string, optional): New state for the sprint (future|active|closed)
- **start_date** (string, optional): New start date for the sprint
- **end_date** (string, optional): New end date for the sprint
- **goal** (string, optional): New goal for the sprint

## Returns

JSON string representing the updated sprint object or an error message.

## Tags

jira, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
