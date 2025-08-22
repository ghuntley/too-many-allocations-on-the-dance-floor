# git_commit

**Type:** Git Repository WRITE Tool

## Description
Records changes to the repository

## Parameters
- `repo_path` (string, required): The path to the Git repository
- `message` (string, required): The commit message

## Return Schema
```json
{
  "type": "text",
  "text": "Changes committed successfully with hash {commit_hash}"
}
```

## Examples

### Commit staged changes
```json
{
  "repo_path": "/path/to/repo",
  "message": "Fix bug in user authentication"
}
```

## Implementation
- Source: `servers/src/git/src/mcp_server_git/server.py` (lines 113-115, 362-367)
- Tool Registration: `servers/src/git/src/mcp_server_git/server.py` (lines 242-246)
