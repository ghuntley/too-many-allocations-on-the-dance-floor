# rerun_failed_jobs

**Type:** Actions Toolset WRITE Tool

## Description
Re-run only the failed jobs in a workflow run

## Parameters
- `owner` (string, required): Repository owner
- `repo` (string, required): Repository name
- `run_id` (number, required): The unique identifier of the workflow run

## Return Schema
```json
{
  "message": "Failed jobs have been queued for re-run",
  "run_id": "number",
  "status": "string",
  "status_code": "number"
}
```

## Examples

### Re-run failed jobs only
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "run_id": 12345678
}
```

## Implementation
- Source: `github-mcp-server/pkg/github/actions.go` (lines 844-906)
- Tool Registration: `github-mcp-server/pkg/github/tools.go` (lines 156-160)
