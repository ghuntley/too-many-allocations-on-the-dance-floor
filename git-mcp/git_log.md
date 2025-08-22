# git_log

Show commit history.

## Parameters

- `max_count` (number, optional): Maximum number of commits to show
- `since` (string, optional): Show commits since specified date
- `author` (string, optional): Filter commits by author

## Usage

Display the commit history with various filtering options.

## Example

```json
{
  "tool": "git_log",
  "arguments": {
    "max_count": 10,
    "author": "user@example.com"
  }
}
```

## Response

Returns a list of commits with their details (hash, author, date, message).
