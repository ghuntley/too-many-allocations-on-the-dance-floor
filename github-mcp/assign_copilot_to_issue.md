# assign_copilot_to_issue

Assign Copilot to a specific issue in a GitHub repository.

## Description

Assign GitHub Copilot to a specific issue in a GitHub repository. This will result in a Pull Request created with source code changes to resolve the issue.

This tool uses the GitHub GraphQL API to find the Copilot bot in the repository's suggested actors and assign it to the specified issue.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✓ | Repository owner |
| `repo` | string | ✓ | Repository name |
| `issueNumber` | number | ✓ | Issue number |

## Example Usage

```json
{
  "owner": "octocat",
  "repo": "Hello-World",
  "issueNumber": 123
}
```

## Expected Outcomes

When successfully executed, this tool will result in:
- a Pull Request created with source code changes to resolve the issue

## Reference Links

- [About assigning tasks to Copilot](https://docs.github.com/en/copilot/using-github-copilot/using-copilot-coding-agent-to-work-on-tasks/about-assigning-tasks-to-copilot)

## Return Schema

Returns a text response indicating the success or failure of the assignment:
- Success: "successfully assigned copilot to issue"
- Failure: Error message explaining why Copilot couldn't be assigned

## Error Handling

If Copilot is not available as an assignee for the issue, the tool will return an error message directing users to the GitHub documentation for more information about enabling Copilot for their repository.

## Annotations

- **User Title**: Assign Copilot to issue
- **Read-only**: false
- **Idempotent**: true

## Technical Notes

- Uses GitHub GraphQL API via the `replaceActorsForAssignable` mutation
- Searches for the `copilot-swe-agent` bot in the repository's suggested actors
- Preserves existing assignees when adding Copilot
- Paginated search through suggested actors if needed
