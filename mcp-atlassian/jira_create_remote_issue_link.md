# jira_create_remote_issue_link

Create a remote issue link (web link or Confluence link) for a Jira issue.

This tool allows you to add web links and Confluence links to Jira issues. The links will appear in the issue's "Links" section and can be clicked to navigate to external resources.

## Parameters

- **issue_key** (string): The key of the issue to add the link to (e.g., 'PROJ-123')
- **url** (string): The URL to link to (e.g., 'https://example.com/page' or Confluence page URL)
- **title** (string): The title/name of the link (e.g., 'Documentation Page', 'Confluence Page')
- **summary** (string, optional): Description of the link
- **relationship** (string, optional): Relationship description (e.g., 'causes', 'relates to', 'documentation')
- **icon_url** (string, optional): URL to a 16x16 icon for the link

## Returns

JSON string indicating success or failure.

## Tags

jira, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
