# get_pull_request_files

Get the files changed in a specific pull request.

## Annotations
- **Title**: Get pull request files
- **Read Only**: true

## Input Schema

```json
{
  "type": "object",
  "properties": {
    "owner": {
      "type": "string",
      "description": "Repository owner"
    },
    "repo": {
      "type": "string",
      "description": "Repository name"
    },
    "pullNumber": {
      "type": "number",
      "description": "Pull request number"
    },
    "page": {
      "type": "number",
      "description": "Page number for pagination (min 1)",
      "minimum": 1
    },
    "perPage": {
      "type": "number",
      "description": "Results per page for pagination (min 1, max 100)",
      "minimum": 1,
      "maximum": 100
    }
  },
  "required": ["owner", "repo", "pullNumber"]
}
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| owner | string | Yes | Repository owner |
| repo | string | Yes | Repository name |
| pullNumber | number | Yes | Pull request number |
| page | number | No | Page number for pagination (min 1) |
| perPage | number | No | Results per page for pagination (min 1, max 100) |

## Example Usage

### Basic file listing
```json
{
  "tool": "get_pull_request_files",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "pullNumber": 1
  }
}
```

### With pagination
```json
{
  "tool": "get_pull_request_files",
  "arguments": {
    "owner": "octocat",
    "repo": "Hello-World",
    "pullNumber": 1,
    "page": 1,
    "perPage": 30
  }
}
```

## Return Schema

Returns an array of file objects, each containing:
- **filename**: The file path relative to repository root
- **status**: The status of the file (added, modified, removed, renamed)
- **additions**: Number of lines added
- **deletions**: Number of lines deleted
- **changes**: Total number of changes (additions + deletions)
- **sha**: The SHA of the file
- **blob_url**: URL to view the file blob
- **raw_url**: URL to the raw file content
- **contents_url**: API URL for file contents
- **patch**: The unified diff patch (for text files)

Example file object:
```json
{
  "filename": "src/main.js",
  "status": "modified",
  "additions": 15,
  "deletions": 3,
  "changes": 18,
  "sha": "bbcd538c8e72b8c175046e27cc8f907076331401",
  "blob_url": "https://github.com/octocat/Hello-World/blob/6dcb09b5b57875f334f61aebed695e2e4193db5e/src/main.js",
  "raw_url": "https://github.com/octocat/Hello-World/raw/6dcb09b5b57875f334f61aebed695e2e4193db5e/src/main.js",
  "contents_url": "https://api.github.com/repos/octocat/Hello-World/contents/src/main.js?ref=6dcb09b5b57875f334f61aebed695e2e4193db5e",
  "patch": "@@ -1,3 +1,5 @@\n console.log('hello world');\n+console.log('new feature');\n console.log('goodbye world');"
}
```

## Tool Implementation

This tool uses the GitHub REST API `GET /repos/{owner}/{repo}/pulls/{pull_number}/files` endpoint to retrieve the list of files changed in a pull request.
