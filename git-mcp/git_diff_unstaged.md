# git_diff_unstaged

**Type:** Git Repository QUERY Tool

## Description
Shows changes in the working directory that are not yet staged

## Parameters
- `repo_path` (string, required): The path to the Git repository
- `context_lines` (integer, optional): Number of context lines to show in diff output (default: 3)

## Return Schema
```json
{
  "type": "text",
  "text": "Unstaged changes:\n{diff_output}"
}
```

## Examples

### Show unstaged changes with default context
```json
{
  "repo_path": "/path/to/repo"
}
```

### Show unstaged changes with custom context lines
```json
{
  "repo_path": "/path/to/repo",
  "context_lines": 5
}
```

## Implementation
- Source: `servers/src/git/src/mcp_server_git/server.py` (lines 104-105, 341-346)
- Tool Registration: `servers/src/git/src/mcp_server_git/server.py` (lines 227-231)
