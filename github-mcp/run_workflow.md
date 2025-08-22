# run_workflow

**Type:** Actions Toolset WRITE Tool

## Description
Run an Actions workflow by workflow ID or filename

## Parameters
- `owner` (string, required): Repository owner
- `repo` (string, required): Repository name  
- `workflow_id` (string, required): The workflow ID (numeric) or workflow file name (e.g., main.yml, ci.yaml)
- `ref` (string, required): The git reference for the workflow. The reference can be a branch or tag name
- `inputs` (object, optional): Inputs the workflow accepts

## Return Schema
```json
{
  "message": "Workflow run has been queued",
  "workflow_type": "workflow_id" | "workflow_file", 
  "workflow_id": "string",
  "ref": "string",
  "inputs": "object",
  "status": "string",
  "status_code": "number"
}
```

## Examples

### Run workflow by filename
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "workflow_id": "ci.yml",
  "ref": "main",
  "inputs": {
    "environment": "staging"
  }
}
```

### Run workflow by ID
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "workflow_id": "12345",
  "ref": "develop"
}
```

## Implementation
- Source: `github-mcp-server/pkg/github/actions.go` (lines 224-321)
- Tool Registration: `github-mcp-server/pkg/github/tools.go` (lines 156-160)
