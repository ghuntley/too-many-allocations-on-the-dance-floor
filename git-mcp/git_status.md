# git_status

**Type:** Git Repository QUERY Tool

## Description
Shows the working tree status

## Parameters
- `repo_path` (string, required): The path to the Git repository

## Return Schema
```json
{
  "type": "text",
  "text": "Repository status:\n{status_output}"
}
```

## Examples

### Check repository status
```json
{
  "repo_path": "/path/to/repo"
}
```

## Implementation
- Source: `servers/src/git/src/mcp_server_git/server.py` (lines 101-102, 334-339)
- Tool Registration: `servers/src/git/src/mcp_server_git/server.py` (lines 222-226)
