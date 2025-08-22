# cancel_workflow_run

**Type:** Actions Toolset WRITE Tool

## Description
Cancel a workflow run

## Parameters
- `owner` (string, required): Repository owner
- `repo` (string, required): Repository name
- `run_id` (number, required): The unique identifier of the workflow run

## Return Schema
```json
{
  "message": "Workflow run has been cancelled",
  "run_id": "number",
  "status": "string",
  "status_code": "number"
}
```

## Examples

### Cancel workflow run
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 12345678
}
```

## Implementation
- Source: `github-mcp-server/pkg/github/actions.go` (lines 907-970)
- Tool Registration: `github-mcp-server/pkg/github/tools.go` (lines 156-160)
