# git_diff_staged

**Type:** Git Repository QUERY Tool

## Description
Shows changes that are staged for commit

## Parameters
- `repo_path` (string, required): The path to the Git repository
- `context_lines` (integer, optional): Number of context lines to show in diff output (default: 3)

## Return Schema
```json
{
  "type": "text",
  "text": "Staged changes:\n{diff_output}"
}
```

## Examples

### Show staged changes with default context
```json
{
  "repo_path": "/path/to/repo"
}
```

### Show staged changes with custom context lines
```json
{
  "repo_path": "/path/to/repo",
  "context_lines": 5
}
```

## Implementation
- Source: `servers/src/git/src/mcp_server_git/server.py` (lines 107-108, 348-353)
- Tool Registration: `servers/src/git/src/mcp_server_git/server.py` (lines 232-236)
