# delete_observations

Delete specific observations from entities in the knowledge graph while preserving the entities themselves.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `deletions` | array | ✅ | Array of deletion objects specifying which observations to remove |

### Deletion Object Properties

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `entityName` | string | ✅ | The name of the entity containing the observations |
| `observations` | array | ✅ | Array of observation strings to delete |

## Examples

### Delete observations from a single entity
```json
{
  "deletions": [
    {
      "entityName": "John_Smith",
      "observations": ["Outdated skill", "Old phone number"]
    }
  ]
}
```

### Delete observations from multiple entities
```json
{
  "deletions": [
    {
      "entityName": "John_Smith",
      "observations": ["Old email address"]
    },
    {
      "entityName": "Anthropic",
      "observations": ["Previous office location", "Outdated team size"]
    }
  ]
}
```

## Return Schema

```json
{
  "content": [
    {
      "type": "text",
      "text": "Observations deleted successfully"
    }
  ]
}
```

## Notes

- Silent operation if entity doesn't exist (no error thrown)
- Silent operation if observation doesn't exist in the entity
- Only removes specified observations, leaving other observations intact
- Does not delete the entity itself, even if all observations are removed
- Useful for updating outdated or incorrect information
- Deletion is permanent and cannot be undone
