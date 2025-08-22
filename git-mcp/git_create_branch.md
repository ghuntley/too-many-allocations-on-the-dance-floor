# git_create_branch

Create a new Git branch.

## Parameters

- `branch_name` (string): Name of the new branch to create
- `start_point` (string, optional): Starting point for the new branch

## Usage

Create a new branch from the current HEAD or specified starting point.

## Example

```json
{
  "tool": "git_create_branch",
  "arguments": {
    "branch_name": "feature-new-functionality",
    "start_point": "develop"
  }
}
```

## Response

Returns confirmation that the branch has been created.
