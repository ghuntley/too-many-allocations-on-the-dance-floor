# open_nodes

Retrieve specific nodes from the knowledge graph by their exact names, returning the requested entities and relations between them.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `names` | array | ✅ | Array of entity names to retrieve |

## Examples

### Open a single node
```json
{
  "names": ["John_Smith"]
}
```

### Open multiple nodes
```json
{
  "names": ["John_Smith", "Anthropic", "Sarah_Johnson"]
}
```

## Return Schema

```json
{
  "content": [
    {
      "type": "text",
      "text": "{\"entities\": [...], \"relations\": [...]}"
    }
  ]
}
```

### Example Return Value
```json
{
  "entities": [
    {
      "name": "John_Smith",
      "entityType": "person",
      "observations": ["Speaks fluent Spanish", "Graduated in 2019"]
    },
    {
      "name": "Anthropic",
      "entityType": "organization",
      "observations": ["AI safety company", "Founded in 2021"]
    }
  ],
  "relations": [
    {
      "from": "John_Smith",
      "to": "Anthropic",
      "relationType": "works_at"
    }
  ]
}
```

## Notes

- Requires exact entity name matches (case-sensitive)
- Returns only the requested entities that exist in the graph
- Includes relations only between the requested entities
- Silently skips non-existent entity names (no error thrown)
- Useful for retrieving specific known entities and their interconnections
- Empty results return `{"entities": [], "relations": []}`
- More precise than `search_nodes` when you know exact entity names
