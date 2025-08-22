# add_observations

Add new observations to existing entities in the knowledge graph. Observations are discrete pieces of information that provide additional context about entities.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `observations` | array | ✅ | Array of observation objects to add |

### Observation Object Properties

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `entityName` | string | ✅ | The name of the entity to add observations to |
| `contents` | array | ✅ | Array of observation strings to add |

## Examples

### Add observations to a single entity
```json
{
  "observations": [
    {
      "entityName": "John_Smith",
      "contents": ["Enjoys playing guitar", "Has a PhD in Computer Science"]
    }
  ]
}
```

### Add observations to multiple entities
```json
{
  "observations": [
    {
      "entityName": "John_Smith",
      "contents": ["Recently moved to Seattle", "Learning French"]
    },
    {
      "entityName": "Anthropic",
      "contents": ["Released Claude 3", "Focus on AI safety research"]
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
      "text": "[Array showing entityName and addedObservations for each entity]"
    }
  ]
}
```

### Example Return Value
```json
[
  {
    "entityName": "John_Smith",
    "addedObservations": ["Recently moved to Seattle", "Learning French"]
  }
]
```

## Notes

- The target entity must exist before adding observations
- Duplicate observations are automatically filtered out
- Observations should be atomic (one fact per observation)
- Returns only the observations that were actually added (excluding duplicates)
- Throws an error if the specified entity doesn't exist
- Observations are stored as strings and should be descriptive
