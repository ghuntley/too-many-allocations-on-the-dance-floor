# create_entities

Create multiple new entities in the knowledge graph. Entities are the primary nodes that store information with unique names, types, and associated observations.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `entities` | array | ✅ | Array of entity objects to create |

### Entity Object Properties

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `name` | string | ✅ | The unique name/identifier of the entity |
| `entityType` | string | ✅ | The type/category of the entity (e.g., "person", "organization", "event") |
| `observations` | array | ✅ | Array of observation strings associated with the entity |

## Examples

### Create a single person entity
```json
{
  "entities": [
    {
      "name": "John_Smith",
      "entityType": "person",
      "observations": ["Speaks fluent Spanish", "Graduated in 2019", "Prefers morning meetings"]
    }
  ]
}
```

### Create multiple entities
```json
{
  "entities": [
    {
      "name": "John_Smith",
      "entityType": "person",
      "observations": ["Speaks fluent Spanish", "Works remotely"]
    },
    {
      "name": "Anthropic",
      "entityType": "organization",
      "observations": ["AI safety company", "Founded in 2021"]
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
      "text": "[Array of newly created entities in JSON format]"
    }
  ]
}
```

## Notes

- Entities with existing names are ignored (no duplicates created)
- Entity names should be unique identifiers
- Observations should be atomic facts (one piece of information per observation)
- Entity types help categorize and organize the knowledge graph
- Returns only the entities that were actually created (excluding existing ones)
