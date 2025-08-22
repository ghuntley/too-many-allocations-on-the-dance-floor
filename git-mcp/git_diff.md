# git_diff

**Type:** Git Repository QUERY Tool

## Description
Shows differences between branches or commits

## Parameters
- `repo_path` (string, required): The path to the Git repository
- `target` (string, required): The branch or commit to compare against
- `context_lines` (integer, optional): Number of context lines to show in diff output (default: 3)

## Return Schema
```json
{
  "type": "text",
  "text": "Diff with {target}:\n{diff_output}"
}
```

## Examples

### Compare with a branch
```json
{
  "repo_path": "/path/to/repo",
  "target": "main"
}
```

### Compare with a commit hash
```json
{
  "repo_path": "/path/to/repo",
  "target": "abc123def",
  "context_lines": 5
}
```

## Implementation
- Source: `servers/src/git/src/mcp_server_git/server.py` (lines 110-111, 355-360)
- Tool Registration: `servers/src/git/src/mcp_server_git/server.py` (lines 237-241)
