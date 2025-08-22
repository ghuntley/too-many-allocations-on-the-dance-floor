# list_objects

List database objects (tables, views, sequences, or extensions) within a specified schema. Perfect for exploring database structure and understanding object organization.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `schema_name` | string | ✅ | Schema name to list objects from |
| `object_type` | string | ❌ | Object type: 'table', 'view', 'sequence', or 'extension' (default: 'table') |

## Examples

### List tables in a schema
```json
{
  "schema_name": "public"
}
```

### List views in a schema
```json
{
  "schema_name": "public",
  "object_type": "view"
}
```

### List sequences in a schema
```json
{
  "schema_name": "public",
  "object_type": "sequence"
}
```

### List extensions (schema-independent)
```json
{
  "schema_name": "public",
  "object_type": "extension"
}
```

## Return Schema

### For tables and views:
```json
[
  {
    "schema": "public",
    "name": "users",
    "type": "BASE TABLE"
  },
  {
    "schema": "public", 
    "name": "user_profiles",
    "type": "VIEW"
  }
]
```

### For sequences:
```json
[
  {
    "schema": "public",
    "name": "users_id_seq",
    "data_type": "bigint"
  }
]
```

### For extensions:
```json
[
  {
    "name": "uuid-ossp",
    "version": "1.1",
    "relocatable": true
  }
]
```

## Notes

- This tool is read-only and does not modify any data
- Results are ordered by object name
- Extensions are not schema-specific and will show all installed extensions
- Supported object types: table, view, sequence, extension
- Returns empty array if no objects are found in the specified schema
