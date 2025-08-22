# git_reset

Reset current HEAD to specified state.

## Parameters

- `mode` (string): Reset mode (soft, mixed, hard)
- `commit` (string, optional): Commit hash or reference to reset to

## Usage

Reset the repository state to a previous commit or unstage changes.

## Example

```json
{
  "tool": "git_reset",
  "arguments": {
    "mode": "mixed",
    "commit": "HEAD~1"
  }
}
```

## Response

Returns confirmation of the reset operation and current repository status.
