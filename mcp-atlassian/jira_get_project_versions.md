# jira_get_project_versions

Get all fix versions for a specific Jira project, including version metadata and release information.

## Parameters

- **project_key** (string): Jira project key (e.g., 'PROJ')

## Returns

JSON string representing a list of project versions with the following properties:
- id: Version ID
- name: Version name (e.g., "v1.2.0", "Sprint 21")
- description: Version description
- archived: Whether the version is archived
- released: Whether the version has been released
- releaseDate: Planned or actual release date
- userReleaseDate: User-friendly release date
- projectId: Associated project ID

## Examples

Get versions for a specific project:
```
jira_get_project_versions("MYPROJ")
```

Common use cases:
- Planning release schedules and version management
- Tracking version progress and completion status
- Building version selection interfaces for issue assignment
- Generating release reports and version analytics
- Managing version-based project milestones

## Tags

jira, read

## Notes

- Versions are used for release planning and issue tracking
- Both released and unreleased versions are included
- Archived versions may be excluded from some project views
- Version names should follow consistent naming conventions
- Essential for fix version assignment in issue management
