# jira_get_project_issues

Get all issues for a specific Jira project with pagination support for comprehensive project analysis.

## Parameters

- **project_key** (string): The project key (e.g., 'PROJ', 'DEV', 'MYTEAM')
- **limit** (integer, optional): Maximum number of results (1-50). Default: 10
- **start_at** (integer, optional): Starting index for pagination (0-based). Default: 0

## Returns

JSON string representing the search results including pagination info with the following structure:
- issues: Array of issue objects with standard fields (key, summary, status, assignee, etc.)
- total: Total number of issues in the project
- startAt: Starting index of returned results
- maxResults: Maximum results per page
- isLast: Whether this is the last page of results

## Examples

Get first page of project issues:
```
jira_get_project_issues("MYPROJ")
```

Get more issues with larger page size:
```
jira_get_project_issues("MYPROJ", 50, 0)
```

Get second page of results:
```
jira_get_project_issues("MYPROJ", 25, 25)
```

Common use cases:
- Project health monitoring and issue analysis
- Generating comprehensive project reports
- Bulk processing of project issues for migration
- Building project dashboards and metrics
- Conducting project audits and reviews

## Tags

jira, read

## Notes

- Results are paginated to handle projects with many issues efficiently
- Issues are returned in creation order by default
- Includes all issue types (stories, bugs, tasks, epics, etc.)
- Respects project permissions and visibility settings
- For advanced filtering, consider using jira_search with JQL instead
