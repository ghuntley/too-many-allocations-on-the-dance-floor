# delete_entities

Delete multiple entities and their associated relations from the knowledge graph. This performs cascading deletion to maintain graph integrity.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `entityNames` | array | ✅ | Array of entity names to delete |

## Examples

### Delete a single entity
```json
{
  "entityNames": ["John_Smith"]
}
```

### Delete multiple entities
```json
{
  "entityNames": ["John_Smith", "Old_Project", "Deprecated_Service"]
}
```

## Return Schema

```json
{
  "content": [
    {
      "type": "text",
      "text": "Entities deleted successfully"
    }
  ]
}
```

## Notes

- Performs cascading deletion: removes all relations where the entity appears as either `from` or `to`
- Silent operation if entity doesn't exist (no error thrown)
- Deletion is permanent and cannot be undone
- All observations associated with the entity are also deleted
- Use with caution as this can break existing relations in the knowledge graph
- Consider using `delete_relations` first if you want to preserve related entities
