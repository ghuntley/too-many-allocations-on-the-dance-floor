# jira_create_version

Create a new fix version in a Jira project.

## Parameters

- **project_key** (string): Jira project key (e.g., 'PROJ')
- **name** (string): Name of the version
- **start_date** (string, optional): Start date (YYYY-MM-DD)
- **release_date** (string, optional): Release date (YYYY-MM-DD)
- **description** (string, optional): Description of the version

## Returns

JSON string of the created version object.

## Tags

jira, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
