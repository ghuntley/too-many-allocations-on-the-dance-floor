# jira_get_sprint_issues

Get all issues assigned to a specific sprint with customizable field selection and pagination.

## Parameters

- **sprint_id** (string): The id of the sprint (e.g., '10001')
- **fields** (string, optional): Comma-separated fields to return in the results. Use '*all' for all fields, or specify individual fields like 'summary,status,assignee,priority'
- **start_at** (integer, optional): Starting index for pagination (0-based). Default: 0
- **limit** (integer, optional): Maximum number of results (1-50). Default: 10
- **expand** (string, optional): Optional fields to expand in the response (e.g., 'changelog'). Default: "version"

## Returns

JSON string representing the search results including pagination info with the following structure:
- issues: Array of issue objects with requested fields
- total: Total number of issues in the sprint
- startAt: Starting index of returned results
- maxResults: Maximum results per page
- expand: Fields that were expanded in the response

## Examples

Get basic sprint issues:
```
jira_get_sprint_issues("10001")
```

Get sprint issues with specific fields:
```
jira_get_sprint_issues("10001", "summary,status,assignee,priority,storypoints")
```

Get all sprint issues with expanded changelog:
```
jira_get_sprint_issues("10001", "*all", 0, 50, "changelog")
```

Common use cases:
- Sprint planning and capacity management
- Tracking sprint progress and completion status
- Generating sprint reports and burndown charts
- Monitoring team workload and issue distribution
- Creating sprint retrospective data analysis

## Tags

jira, read

## Notes

- Results are paginated to handle large sprints efficiently
- Field selection helps optimize performance for specific use cases
- Expanded fields provide additional context but increase response size
- Issues remain associated with sprint even after sprint completion
- Useful for sprint velocity calculations and team performance metrics
