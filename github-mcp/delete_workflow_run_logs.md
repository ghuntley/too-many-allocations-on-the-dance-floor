# delete_workflow_run_logs

**Type:** Actions Toolset WRITE Tool  
**⚠️ Destructive Operation**

## Description
Delete logs for a workflow run (marked as destructive operation)

## Parameters
- `owner` (string, required): Repository owner
- `repo` (string, required): Repository name
- `run_id` (number, required): The unique identifier of the workflow run

## Return Schema
```json
{
  "message": "Workflow run logs have been deleted",
  "run_id": "number",
  "status": "string",
  "status_code": "number"
}
```

## Examples

### Delete workflow run logs
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 12345678
}
```

## Implementation
- Source: `github-mcp-server/pkg/github/actions.go` (lines 1106-1168)
- Tool Registration: `github-mcp-server/pkg/github/tools.go` (lines 156-160)

## Important Notes
- This is a destructive operation that permanently deletes workflow run logs
- Use with caution as logs cannot be recovered once deleted
