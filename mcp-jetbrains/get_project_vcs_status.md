# get_project_vcs_status

Retrieves the current version control status of files in the project.

## Parameters

None

## Example Usage

```json
{}
```

## Return Schema

Returns version control status information:
- `branch`: Current branch name
- `modified_files`: Array of modified file paths
- `added_files`: Array of newly added file paths
- `deleted_files`: Array of deleted file paths
- `untracked_files`: Array of untracked file paths
- `staged_files`: Array of staged file paths
- `commits_ahead`: Number of commits ahead of remote
- `commits_behind`: Number of commits behind remote

## Annotations

- **Tags**: vcs, git, status
- **Read-only**: true
- **Idempotent**: true
