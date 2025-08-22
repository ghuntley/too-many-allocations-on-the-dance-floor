# jira_get_worklog

Get all worklog entries for a Jira issue, including time tracking and work attribution information.

## Parameters

- **issue_key** (string): Jira issue key (e.g., 'PROJ-123')

## Returns

JSON string representing the worklog entries with the following properties:
- id: Worklog entry ID
- author: User who logged the work
- comment: Work description/comment
- created: When the worklog was created
- updated: When the worklog was last updated
- started: When the work was performed
- timeSpent: Human-readable time spent (e.g., "2h 30m")
- timeSpentSeconds: Time spent in seconds
- visibility: Visibility restrictions (if any)

## Examples

Get worklog for a specific issue:
```
jira_get_worklog("PROJ-123")
```

Common use cases:
- Tracking time spent on issues and projects
- Generating timesheet and billing reports
- Analyzing team productivity and work patterns
- Monitoring project progress and resource allocation
- Auditing work attribution and effort distribution

## Tags

jira, read

## Notes

- Worklog entries are ordered by creation date
- Visibility may be restricted based on user permissions
- Time spent is tracked in seconds with human-readable display
- Comments may contain detailed work descriptions
- Essential for time tracking and project management reporting
