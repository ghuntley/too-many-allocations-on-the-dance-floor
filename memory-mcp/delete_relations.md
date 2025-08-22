# delete_relations

Delete multiple specific relations from the knowledge graph while preserving the entities involved.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `relations` | array | ✅ | Array of relation objects to delete |

### Relation Object Properties

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `from` | string | ✅ | The name of the entity where the relation starts |
| `to` | string | ✅ | The name of the entity where the relation ends |
| `relationType` | string | ✅ | The type of the relation to delete |

## Examples

### Delete a single relation
```json
{
  "relations": [
    {
      "from": "John_Smith",
      "to": "Old_Company",
      "relationType": "works_at"
    }
  ]
}
```

### Delete multiple relations
```json
{
  "relations": [
    {
      "from": "John_Smith",
      "to": "Old_Company",
      "relationType": "works_at"
    },
    {
      "from": "Old_Project",
      "to": "Anthropic",
      "relationType": "managed_by"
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
      "text": "Relations deleted successfully"
    }
  ]
}
```

## Notes

- Silent operation if relation doesn't exist (no error thrown)
- Requires exact match of all three properties (`from`, `to`, `relationType`)
- Does not delete the entities involved in the relation
- Useful for updating relationship status or removing outdated connections
- Deletion is permanent and cannot be undone
- Relations are directional, so order of `from` and `to` matters
