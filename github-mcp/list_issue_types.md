# list_issue_types

List supported issue types for repository owner (organization).

## Description

Retrieve a list of supported issue types available for an organization. Issue types are custom configurations that organizations can set up to categorize and structure issues with predefined templates and workflows.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `owner` | string | Yes | The organization owner of the repository |

## Example Usage

### Get issue types for an organization
```json
{
  "owner": "github"
}
```

### Check available issue types for a company
```json
{
  "owner": "microsoft"
}
```

## Return Schema

Returns a JSON array containing issue type objects. Each issue type object includes:

- **id**: Unique identifier for the issue type
- **name**: Display name of the issue type
- **description**: Description of the issue type purpose
- **template**: Associated issue template (if any)
- **configuration**: Type-specific settings and properties

Example response structure:
```json
[
  {
    "id": "bug_report",
    "name": "Bug Report",
    "description": "Create a report to help us improve",
    "template": {
      "title": "Bug Report Template",
      "body": "## Describe the bug\n\n## Steps to reproduce\n\n## Expected behavior\n\n## Screenshots"
    },
    "configuration": {
      "assignees": ["maintainer1"],
      "labels": ["bug", "triage"],
      "projects": ["Bug Tracking"]
    }
  },
  {
    "id": "feature_request",
    "name": "Feature Request",
    "description": "Suggest an idea for this project",
    "template": {
      "title": "Feature Request Template",
      "body": "## Is your feature request related to a problem?\n\n## Describe the solution\n\n## Additional context"
    },
    "configuration": {
      "assignees": ["product-manager"],
      "labels": ["enhancement"],
      "projects": ["Roadmap"]
    }
  }
]
```

## Tool Properties

- **Title**: List available issue types
- **Read-only**: Yes
- **Type**: READ operation

## Notes

- Only works with organizations that have configured issue types
- Individual user repositories may not have issue types configured
- Issue types are part of GitHub's advanced project management features
- May return empty array if no issue types are configured
- Requires appropriate permissions to view organization settings

## Use Cases

- Discovering available issue templates before creating issues
- Understanding organization's issue categorization system
- Building integrations that respect organization issue workflows
- Automating issue creation with proper typing

## Related Tools

- `create_issue`: Use with discovered issue types for proper categorization
- `get_issue`: View issues created with specific types
- `list_issues`: Filter issues by type (if supported)

## Error Handling

- Returns error if organization doesn't exist
- Returns error if user lacks permission to view organization data
- May return empty array for organizations without configured issue types
- Returns error for individual user accounts (non-organizations)
