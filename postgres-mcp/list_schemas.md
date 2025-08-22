# list_schemas

List all database schemas in the PostgreSQL database. Perfect for database exploration, understanding database structure, and schema management.

## Parameters

This tool has no parameters.

## Examples

### List all schemas
```json
{}
```

## Return Schema

Returns an array of schema information:

```json
[
  ["schema_name", "schema_owner", "schema_type"],
  ["public", "postgres", "User Schema"],
  ["information_schema", "postgres", "System Information Schema"],
  ["pg_catalog", "postgres", "System Schema"]
]
```

Each entry contains:
- `schema_name`: The name of the schema
- `schema_owner`: The owner of the schema
- `schema_type`: Classification of the schema:
  - `"User Schema"`: User-defined schemas
  - `"System Schema"`: PostgreSQL system schemas (pg_*)
  - `"System Information Schema"`: Standard information schema

## Notes

- This tool is read-only and does not modify any data
- Results are ordered by schema type, then by schema name
- System schemas are automatically classified for easier identification
- All schemas are returned, including system and user schemas
