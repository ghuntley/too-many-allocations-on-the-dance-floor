# git_add

**Type:** Git Repository WRITE Tool

## Description
Adds file contents to the staging area

## Parameters
- `repo_path` (string, required): The path to the Git repository
- `files` (array of strings, required): List of file paths to stage, or ["."] to stage all changes

## Return Schema
```json
{
  "type": "text",
  "text": "Files staged successfully"
}
```

## Examples

### Stage specific files
```json
{
  "repo_path": "/path/to/repo",
  "files": ["src/main.py", "README.md"]
}
```

### Stage all changes
```json
{
  "repo_path": "/path/to/repo",
  "files": ["."]
}
```

## Implementation
- Source: `servers/src/git/src/mcp_server_git/server.py` (lines 117-122, 369-374)
- Tool Registration: `servers/src/git/src/mcp_server_git/server.py` (lines 247-251)
