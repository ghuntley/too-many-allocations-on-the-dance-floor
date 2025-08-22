# create_relations

Create multiple new relations between entities in the knowledge graph. Relations define directed connections and should be expressed in active voice.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `relations` | array | ✅ | Array of relation objects to create |

### Relation Object Properties

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `from` | string | ✅ | The name of the entity where the relation starts |
| `to` | string | ✅ | The name of the entity where the relation ends |
| `relationType` | string | ✅ | The type of relation in active voice |

## Examples

### Create a single relation
```json
{
  "relations": [
    {
      "from": "John_Smith",
      "to": "Anthropic",
      "relationType": "works_at"
    }
  ]
}
```

### Create multiple relations
```json
{
  "relations": [
    {
      "from": "John_Smith",
      "to": "Anthropic",
      "relationType": "works_at"
    },
    {
      "from": "John_Smith",
      "to": "Sarah_Johnson",
      "relationType": "reports_to"
    },
    {
      "from": "Anthropic",
      "to": "San_Francisco",
      "relationType": "located_in"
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
      "text": "[Array of newly created relations in JSON format]"
    }
  ]
}
```

## Notes

- Relations are directional (from → to)
- Duplicate relations are automatically skipped
- Relations should be in active voice (e.g., "works_at", "manages", "owns")
- Both entities must exist before creating relations between them
- Relations help establish context and connections in the knowledge graph
- Returns only the relations that were actually created (excluding duplicates)
