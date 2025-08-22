# jira_get_link_types

Get all available issue link types that can be used to create relationships between Jira issues.

## Parameters

None

## Returns

JSON string representing a list of available issue link types with the following properties:
- id: Link type ID
- name: Link type name (e.g., "Blocks", "Relates", "Duplicates")
- inward: Inward relationship description (e.g., "is blocked by")
- outward: Outward relationship description (e.g., "blocks")
- self: API URL for the link type

## Examples

Get all available link types:
```
jira_get_link_types()
```

Common use cases:
- Discovering available relationship types before creating issue links
- Building dynamic link type selection interfaces
- Validating link types for automation workflows
- Understanding project relationship capabilities
- Creating comprehensive issue relationship documentation

## Tags

jira, read

## Notes

- Link types are defined at the Jira instance level
- Common link types include: Blocks, Clones, Duplicates, Relates, Causes, etc.
- Each link type has directional descriptions (inward/outward)
- Required for using jira_create_issue_link tool effectively
- Link types may be restricted by project or issue type configuration
