# jira_get_all_projects

Get all Jira projects accessible to the current user, with optional filtering for archived projects.

## Parameters

- **include_archived** (boolean, optional): Whether to include archived projects in the results. Default: false

## Returns

JSON string representing a list of project objects accessible to the user with the following properties:
- id: Project ID
- key: Project key (always uppercase)
- name: Project display name
- description: Project description
- lead: Project lead user information
- projectTypeKey: Type of project (software, business, etc.)
- archived: Whether the project is archived
- simplified: Whether the project uses simplified workflow

## Examples

Get all active projects:
```
jira_get_all_projects()
```

Get all projects including archived:
```
jira_get_all_projects(true)
```

Common use cases:
- Discovering available projects for issue creation
- Building project selection interfaces
- Auditing project access and permissions
- Generating project reports and analytics
- Setting up project-based automation workflows

## Tags

jira, read

## Notes

- Project keys are always returned in uppercase format
- Results respect JIRA_PROJECTS_FILTER environment variable if configured
- Only returns projects where user has browse permission
- Archived projects are excluded by default for better performance
- Useful for building dynamic project selection lists
