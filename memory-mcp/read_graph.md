# read_graph

Read the entire knowledge graph, returning all entities and relations stored in memory.

## Parameters

This tool requires no parameters.

## Examples

### Read complete graph
```json
{}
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

- Returns the complete knowledge graph structure
- Includes all entities with their observations and all relations
- Useful for getting a complete overview of stored knowledge
- May return large amounts of data if the knowledge graph is extensive
- The returned JSON is formatted with proper indentation for readability
- Empty graph returns `{"entities": [], "relations": []}`
