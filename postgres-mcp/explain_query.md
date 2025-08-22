# explain_query

Explains the execution plan for a SQL query, showing how the database will execute it and provides detailed cost estimates.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `sql` | string | ✅ | SQL query to explain |
| `analyze` | boolean | ❌ | When True, actually runs the query to show real execution statistics instead of estimates. Takes longer but provides more accurate information. (default: false) |
| `hypothetical_indexes` | array | ❌ | A list of hypothetical indexes to simulate. Each index must be a dictionary with 'table', 'columns', and optional 'using' keys. (default: []) |

## Hypothetical Index Format

Each hypothetical index should be structured as:

```json
{
  "table": "table_name",
  "columns": ["column1", "column2"],
  "using": "btree"
}
```

Where:
- `table`: The table name to add the index to (e.g., 'users')
- `columns`: List of column names to include in the index (e.g., ['email'] or ['last_name', 'first_name'])
- `using`: Optional index method (default: 'btree', other options include 'hash', 'gist', etc.)

## Examples

### Basic query explanation
```json
{
  "sql": "SELECT * FROM users WHERE email = 'john@example.com'"
}
```

### Query explanation with analysis
```json
{
  "sql": "SELECT u.name, p.title FROM users u JOIN posts p ON u.id = p.user_id WHERE u.active = true",
  "analyze": true
}
```

### Query explanation with hypothetical indexes
```json
{
  "sql": "SELECT * FROM users WHERE email = 'john@example.com' ORDER BY created_at DESC",
  "hypothetical_indexes": [
    {
      "table": "users",
      "columns": ["email"],
      "using": "btree"
    },
    {
      "table": "users", 
      "columns": ["created_at"]
    }
  ]
}
```

### Complex query with multiple hypothetical indexes
```json
{
  "sql": "SELECT u.name, COUNT(p.id) FROM users u LEFT JOIN posts p ON u.id = p.user_id WHERE u.created_at >= '2023-01-01' GROUP BY u.id, u.name ORDER BY COUNT(p.id) DESC",
  "hypothetical_indexes": [
    {
      "table": "users",
      "columns": ["created_at", "id"]
    },
    {
      "table": "posts", 
      "columns": ["user_id"]
    }
  ]
}
```

## Return Schema

Returns a detailed execution plan in text format:

```
Query Plan:
────────────────────────────────────────────────────
Seq Scan on users  (cost=0.00..15.00 rows=1 width=68)
  Filter: ((email)::text = 'john@example.com'::text)
  
Planning Time: 0.123 ms
Execution Time: 1.456 ms

Cost Breakdown:
- Startup Cost: 0.00
- Total Cost: 15.00
- Estimated Rows: 1
- Estimated Width: 68 bytes

Index Recommendations:
Consider adding an index on users.email for better performance
```

## Features

- **Cost Estimation**: Shows startup and total costs for query execution
- **Row Estimation**: Predicts number of rows that will be processed
- **Filter Analysis**: Details which conditions are applied and where
- **Join Analysis**: Shows join methods and costs for multi-table queries
- **Index Usage**: Indicates which indexes are used or could be beneficial
- **Hypothetical Indexes**: Simulate the impact of potential indexes using HypoPG extension
- **Timing Information**: When analyze=true, shows actual execution times

## Requirements

- For hypothetical indexes functionality, the `hypopg` extension must be installed in the database
- The `analyze` option will actually execute the query, so use with caution on large datasets or destructive operations

## Notes

- EXPLAIN without analyze shows estimated costs based on statistics
- EXPLAIN ANALYZE executes the query and shows actual performance metrics  
- Hypothetical indexes allow testing index effectiveness without creating them
- Cannot use both `analyze=true` and `hypothetical_indexes` together
- Cost units are arbitrary but relative - lower costs generally mean faster queries
- The tool helps identify performance bottlenecks and optimization opportunities
