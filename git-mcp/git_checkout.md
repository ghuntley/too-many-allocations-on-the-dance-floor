# git_checkout

Switch branches or checkout files.

## Parameters

- `branch_or_path` (string): Branch name to switch to or file path to checkout
- `create_branch` (boolean, optional): Create new branch if it doesn't exist

## Usage

Switch to an existing branch, create and switch to a new branch, or checkout specific files.

## Example

```json
{
  "tool": "git_checkout",
  "arguments": {
    "branch_or_path": "feature-branch",
    "create_branch": true
  }
}
```

## Response

Returns confirmation of the checkout operation and current branch status.
