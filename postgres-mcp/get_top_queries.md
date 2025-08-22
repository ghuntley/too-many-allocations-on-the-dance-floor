# get_top_queries

Reports the slowest or most resource-intensive queries using data from the 'pg_stat_statements' extension.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `sort_by` | string | ❌ | Ranking criteria: 'total_time' for total execution time, 'mean_time' for mean execution time per call, or 'resources' for resource-intensive queries (default: 'resources') |
| `limit` | number | ❌ | Number of queries to return when ranking based on mean_time or total_time (default: 10) |

## Sort Options

- **`resources`**: Shows queries that consume the most system resources (CPU, I/O, memory)
- **`total_time`**: Shows queries with the highest cumulative execution time
- **`mean_time`**: Shows queries with the highest average execution time per call

## Examples

### Get top resource-intensive queries
```json
{
  "sort_by": "resources"
}
```

### Get top 5 queries by total execution time
```json
{
  "sort_by": "total_time",
  "limit": 5
}
```

### Get top 15 queries by average execution time
```json
{
  "sort_by": "mean_time", 
  "limit": 15
}
```

### Get default resource analysis
```json
{}
```

## Return Schema

Returns analysis of top queries with performance metrics:

### For `sort_by="resources"`
```
Top Resource-Intensive Queries Analysis
═══════════════════════════════════════

Query 1: SELECT * FROM large_table WHERE complex_condition
────────────────────────────────────────────────────────────
• Calls: 1,234
• Total Time: 45.67 seconds
• Mean Time: 37.02 ms per call
• Rows: 567,890 total (460 avg per call)
• CPU Usage: High
• I/O Impact: Very High
• Cache Hit Ratio: 23%

Optimization Suggestions:
- Consider adding index on complex_condition columns
- Query scans large portions of table
- Low cache hit ratio indicates I/O bottleneck

Query 2: UPDATE users SET last_login = NOW() WHERE id = $1
──────────────────────────────────────────────────────────
• Calls: 89,456  
• Total Time: 23.12 seconds
• Mean Time: 0.26 ms per call
• Rows: 89,456 total (1 avg per call)
• CPU Usage: Low
• I/O Impact: Medium
• Cache Hit Ratio: 94%

High frequency update - consider batching or caching strategy
```

### For `sort_by="total_time"` or `sort_by="mean_time"`
```
Top Queries by Total Execution Time
═══════════════════════════════════

1. Query Hash: a1b2c3d4e5f6
   SQL: SELECT COUNT(*) FROM orders o JOIN customers c ON o.customer_id = c.id WHERE o.created_at >= $1
   ────────────────────────────────────────────────────────────
   • Total Time: 156.78 seconds
   • Calls: 2,345
   • Mean Time: 66.87 ms
   • Rows: 1,234,567
   • Last Executed: 2023-12-01 10:30:00

2. Query Hash: f6e5d4c3b2a1  
   SQL: UPDATE inventory SET quantity = quantity - $1 WHERE product_id = $2
   ────────────────────────────────────────────────────────────
   • Total Time: 89.23 seconds  
   • Calls: 12,789
   • Mean Time: 6.98 ms
   • Rows: 12,789
   • Last Executed: 2023-12-01 11:45:00
```

## Requirements

- Requires the `pg_stat_statements` extension to be installed and enabled in PostgreSQL
- Extension must be loaded in `shared_preload_libraries` configuration
- Statistics are reset when the extension is reset or the database is restarted

## Notes

- Query texts may be truncated if they exceed the `track_activity_query_size` setting
- Parameters are replaced with placeholders (e.g., $1, $2) to group similar queries
- Statistics accumulate over time since last reset
- The `resources` option provides comprehensive analysis including I/O and cache metrics
- Results help identify performance bottlenecks and optimization opportunities
- Use with database monitoring to track query performance trends over time
