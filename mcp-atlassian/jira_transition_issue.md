# jira_transition_issue

Transition a Jira issue to a new status.

## Parameters

- **issue_key** (string): Jira issue key (e.g., 'PROJ-123')
- **transition_id** (string): ID of the transition to perform. Use the jira_get_transitions tool first to get the available transition IDs for the issue. Example values: '11', '21', '31'
- **fields** (object, optional): Dictionary of fields to update during the transition. Some transitions require specific fields to be set (e.g., resolution). Example: {'resolution': {'name': 'Fixed'}}
- **comment** (string, optional): Comment to add during the transition. This will be visible in the issue history.

## Returns

JSON string representing the updated issue object.

## Tags

jira, write

## Notes

This is a write operation that requires appropriate permissions and may be disabled in read-only mode.
