# get_object_details

Show detailed information about a specific database object including columns, constraints, indexes, and metadata. Perfect for understanding table structure and relationships.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `schema_name` | string | ✅ | Schema name containing the object |
| `object_name` | string | ✅ | Name of the object to examine |
| `object_type` | string | ❌ | Object type: 'table', 'view', 'sequence', or 'extension' (default: 'table') |

## Examples

### Get table details
```json
{
  "schema_name": "public",
  "object_name": "users"
}
```

### Get view details
```json
{
  "schema_name": "public",
  "object_name": "user_summary",
  "object_type": "view"
}
```

### Get sequence details
```json
{
  "schema_name": "public",
  "object_name": "users_id_seq",
  "object_type": "sequence"
}
```

### Get extension details
```json
{
  "schema_name": "public",
  "object_name": "uuid-ossp",
  "object_type": "extension"
}
```

## Return Schema

### For tables and views:
```json
{
  "basic": {
    "schema": "public",
    "name": "users",
    "type": "table"
  },
  "columns": [
    {
      "column": "id",
      "data_type": "bigint",
      "is_nullable": "NO",
      "default": "nextval('users_id_seq'::regclass)"
    },
    {
      "column": "email",
      "data_type": "character varying",
      "is_nullable": "NO",
      "default": null
    }
  ],
  "constraints": [
    {
      "name": "users_pkey",
      "type": "PRIMARY KEY",
      "columns": ["id"]
    },
    {
      "name": "users_email_key",
      "type": "UNIQUE",
      "columns": ["email"]
    }
  ],
  "indexes": [
    {
      "name": "users_pkey",
      "definition": "CREATE UNIQUE INDEX users_pkey ON public.users USING btree (id)"
    }
  ]
}
```

### For sequences:
```json
{
  "schema": "public",
  "name": "users_id_seq",
  "data_type": "bigint",
  "start_value": "1",
  "increment": "1"
}
```

### For extensions:
```json
{
  "name": "uuid-ossp",
  "version": "1.1",
  "relocatable": true
}
```

## Notes

- This tool is read-only and does not modify any data
- For tables/views, returns comprehensive information including columns, constraints, and indexes
- Column information includes data type, nullability, and default values
- Constraint information includes primary keys, foreign keys, unique constraints, and check constraints
- Index information includes the complete index definition
- Returns empty object if the specified object is not found
- Extension details are not schema-specific
