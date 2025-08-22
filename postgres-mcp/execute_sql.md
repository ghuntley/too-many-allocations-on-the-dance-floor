# execute_sql

Execute a SQL query against the database.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `sql` | string | ✅ | SQL query to execute |

## Examples

### Execute a SELECT query
```json
{
  "sql": "SELECT * FROM users WHERE active = true LIMIT 10"
}
```

### Execute an INSERT query
```json
{
  "sql": "INSERT INTO users (name, email) VALUES ('John Doe', 'john@example.com')"
}
```

### Execute a complex query with joins
```json
{
  "sql": "SELECT u.name, p.title FROM users u JOIN posts p ON u.id = p.user_id WHERE u.active = true ORDER BY p.created_at DESC"
}
```

### Execute an aggregation query
```json
{
  "sql": "SELECT COUNT(*) as total_users, AVG(age) as average_age FROM users WHERE created_at >= '2023-01-01'"
}
```

## Return Schema

Returns query results as an array of row objects:

```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "active": true,
    "created_at": "2023-12-01T10:30:00Z"
  },
  {
    "id": 2,
    "name": "Jane Smith",
    "email": "jane@example.com", 
    "active": true,
    "created_at": "2023-12-02T14:15:00Z"
  }
]
```

For queries that don't return data (INSERT, UPDATE, DELETE), returns:

```json
"No results"
```

## Access Modes

The tool behavior depends on the server's access mode:

- **Unrestricted mode**: Can execute any SQL query including DDL, DML, and DQL
- **Restricted mode**: Limited to read-only queries with safety features and timeout protection

## Notes

- In restricted mode, dangerous queries are blocked and a 30-second timeout is enforced
- Query results are returned as JSON objects with column names as keys
- NULL values are preserved in the results
- Large result sets are returned in full - consider using LIMIT clauses for performance
- Syntax errors and runtime errors are returned as error messages
- The tool respects the database's transaction isolation level
