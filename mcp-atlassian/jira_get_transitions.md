# jira_get_transitions

Get all available status transitions for a specific Jira issue based on current workflow state.

## Parameters

- **issue_key** (string): Jira issue key (e.g., 'PROJ-123')

## Returns

JSON string representing a list of available transitions with the following properties:
- id: Transition ID
- name: Transition name (e.g., "Start Progress", "Resolve", "Close")
- to: Target status information including id, name, and category
- hasScreen: Whether the transition requires screen interaction
- isGlobal: Whether the transition is globally available
- isInitial: Whether this is an initial transition
- isConditional: Whether the transition has conditions

## Examples

Get available transitions for an issue:
```
jira_get_transitions("PROJ-123")
```

Common use cases:
- Building workflow automation and status progression
- Creating dynamic transition selection interfaces
- Validating workflow state before attempting transitions
- Understanding available next steps in issue lifecycle
- Implementing approval and review processes

## Tags

jira, read

## Notes

- Transitions depend on current issue status and workflow configuration
- User permissions affect which transitions are available
- Some transitions may require additional fields or conditions
- Essential for using jira_transition_issue tool effectively
- Transition availability may vary by issue type and project
