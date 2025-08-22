# analyze_query_indexes

Analyze a list of (up to 10) SQL queries and recommend optimal indexes.

## Description

Analyzes a specific set of SQL queries provided by the user and recommends optimal indexes that would improve their performance. Uses either Database Tuning Advisor (DTA) or LLM-based methods to provide targeted index recommendations for the given query set.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `queries` | array[string] | Yes | List of SQL query strings to analyze (up to 10 queries) |
| `max_index_size_mb` | number | No | Maximum index size in MB (default: 10000) |
| `method` | string | No | Method to use for analysis: "dta" or "llm" (default: "dta") |

## Example Usage

```json
{
  "queries": [
    "SELECT * FROM users WHERE email = 'user@example.com'",
    "SELECT COUNT(*) FROM orders WHERE user_id = 123 AND created_at > '2024-01-01'"
  ],
  "max_index_size_mb": 5000,
  "method": "dta"
}
```

```json
{
  "queries": [
    "SELECT u.name, COUNT(o.id) FROM users u LEFT JOIN orders o ON u.id = o.user_id GROUP BY u.id"
  ],
  "method": "llm"
}
```

## Return Schema

Returns a text analysis containing:

- Index recommendations specific to the provided queries
- Expected performance improvements for each query
- Query execution plan analysis
- Composite index suggestions where beneficial
- Prioritized list of indexes based on impact

## Tool Properties

- **Title**: Analyze query indexes
- **Read-only**: Yes (analysis only, no schema changes)
- **Type**: ANALYSIS operation

## Notes

- Limited to 10 queries maximum per analysis
- Empty query list will return an error
- DTA method uses algorithmic analysis while LLM method uses language model insights
- Analysis considers query complexity and table relationships
- No actual indexes are created - only recommendations are provided
- Queries are analyzed for optimal index structure and column ordering
