# download_workflow_run_artifact

## Description
Get download URL for a workflow run artifact

## Type
Read-only tool

## Parameters

### Required Parameters
- `owner` (string): Repository owner
- `repo` (string): Repository name
- `artifact_id` (number): The unique identifier of the artifact

## Return Schema
Returns a JSON response containing:
- `download_url` (string): Temporary download URL for the artifact as a ZIP archive
- `message` (string): Status message
- `note` (string): Information about the download URL and expiration
- `artifact_id` (number): The artifact ID that was requested

## Example Usage
```json
{
  "owner": "octocat",
  "repo": "hello-world",
  "artifact_id": 987654321
}
```

## Example Response
```json
{
  "download_url": "https://api.github.com/repos/octocat/hello-world/actions/artifacts/987654321/zip",
  "message": "Artifact is available for download",
  "note": "The download_url provides a download link for the artifact as a ZIP archive. The link is temporary and expires after a short time.",
  "artifact_id": 987654321
}
```

## Implementation Notes
- Uses GitHub Actions API to get artifact download URL
- **Temporary URLs**: The download URL is temporary and expires after a short time
- **ZIP format**: Artifacts are provided as ZIP archives
- **Authentication required**: Download URLs require proper authentication
- Useful for retrieving build outputs, test reports, logs, and other workflow-generated files
- Should be used in conjunction with `list_workflow_run_artifacts` to identify available artifacts
