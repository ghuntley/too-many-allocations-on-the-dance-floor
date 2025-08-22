# jira_batch_create_versions

Batch create multiple versions in a Jira project.

## Parameters

- **project_key** (string): Jira project key (e.g., 'PROJ')
- **versions** (string): JSON array of version objects. Each object should contain:
  - name (required): Name of the version
  - startDate (optional): Start date (YYYY-MM-DD)
  - releaseDate (optional): Release date (YYYY-MM-DD)
  - description (optional): Description of the version
  
  Example: [
    {"name": "v1.0", "startDate": "2025-01-01", "releaseDate": "2025-02-01", "description": "First release"},
    {"name": "v2.0"}
  ]

## Returns

JSON array of results, each with success flag, version or error.

## Tags

jira, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
