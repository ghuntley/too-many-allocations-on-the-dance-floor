# search_nodes

Search for nodes in the knowledge graph based on a query string, returning matching entities and their interconnected relations.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `query` | string | ✅ | The search query to match against entity names, types, and observation content |

## Examples

### Search by entity name
```json
{
  "query": "John"
}
```

### Search by entity type
```json
{
  "query": "person"
}
```

### Search by observation content
```json
{
  "query": "Spanish"
}
```

### Search with multiple terms
```json
{
  "query": "Anthropic AI"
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

- Case-insensitive search across entity names, types, and observations
- Returns entities that match the query and relations between matched entities
- Only returns relations where both `from` and `to` entities match the search criteria
- Empty results return `{"entities": [], "relations": []}`
- Uses substring matching (partial matches are included)
- The search is basic text matching, not semantic search
- Useful for finding related information without knowing exact entity names
