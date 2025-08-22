# git_show

Show various types of Git objects.

## Parameters

- `object` (string): Git object to show (commit, tag, tree)
- `format` (string, optional): Output format

## Usage

Display information about Git objects like commits, tags, or trees.

## Example

```json
{
  "tool": "git_show",
  "arguments": {
    "object": "HEAD",
    "format": "oneline"
  }
}
```

## Response

Returns detailed information about the specified Git object.
