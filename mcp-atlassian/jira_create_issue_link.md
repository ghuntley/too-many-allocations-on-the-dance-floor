# jira_create_issue_link

Create a link between two Jira issues.

## Parameters

- **inward_issue_key** (string): Key of the inward issue (e.g., 'PROJ-123')
- **outward_issue_key** (string): Key of the outward issue (e.g., 'PROJ-456')
- **link_type** (string): Type of link (e.g., 'Blocks', 'Relates', 'Duplicates'). Use jira_get_link_types to see available types.
- **comment** (string, optional): Optional comment for the link
- **comment_visibility** (object, optional): Optional visibility settings for the comment as a dictionary with 'type' and 'value' keys

## Returns

JSON string indicating success or providing error details.

## Tags

jira, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
