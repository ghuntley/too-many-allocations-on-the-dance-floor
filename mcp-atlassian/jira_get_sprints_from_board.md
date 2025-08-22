# jira_get_sprints_from_board

Get all sprints from a specific Jira agile board with optional filtering by sprint state.

## Parameters

- **board_id** (string): The id of board (e.g., '1000')
- **state** (string, optional): The state of the sprint (e.g., 'active', 'future', 'closed')
- **start_at** (integer, optional): Starting index for pagination (0-based). Default: 0
- **limit** (integer, optional): Maximum number of results (1-50). Default: 10

## Returns

JSON string representing a list of sprint objects with the following properties:
- id: Sprint ID
- name: Sprint name
- state: Sprint state (active, future, closed)
- startDate: Sprint start date
- endDate: Sprint end date
- completeDate: Sprint completion date (if closed)
- originBoardId: Board where sprint was created
- goal: Sprint goal description

## Examples

Get all sprints from a board:
```
jira_get_sprints_from_board("1000")
```

Get only active sprints:
```
jira_get_sprints_from_board("1000", "active")
```

Get closed sprints with pagination:
```
jira_get_sprints_from_board("1000", "closed", 0, 25)
```

Common use cases:
- Managing sprint planning and scheduling
- Tracking sprint progress and completion rates
- Building sprint selection interfaces for reporting
- Analyzing sprint velocity and team performance
- Creating sprint calendars and timeline views

## Tags

jira, read

## Notes

- Sprint states include: active (in progress), future (planned), closed (completed)
- Active sprints are currently running with work in progress
- Future sprints are planned but not yet started
- Closed sprints have been completed and are archived
- Results are paginated for boards with many sprints
