# analyze_workload_indexes

Analyze frequently executed queries in the database and recommend optimal indexes.

## Description

Analyzes frequently executed queries in the database using either Database Tuning Advisor (DTA) or LLM-based methods to recommend optimal indexes for improved performance. The tool examines query patterns and suggests index configurations that would benefit the workload.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `max_index_size_mb` | number | No | Maximum index size in MB (default: 10000) |
| `method` | string | No | Method to use for analysis: "dta" or "llm" (default: "dta") |

## Example Usage

```json
{
  "max_index_size_mb": 5000,
  "method": "dta"
}
```

```json
{
  "method": "llm"
}
```

## Return Schema

Returns a text analysis containing:

- List of recommended indexes
- Expected performance improvements
- Query patterns analyzed
- Index creation suggestions
- Cost/benefit analysis of proposed indexes

## Tool Properties

- **Title**: Analyze workload indexes
- **Read-only**: Yes (analysis only, no schema changes)
- **Type**: ANALYSIS operation

## Notes

- Requires `pg_stat_statements` extension to be enabled for workload analysis
- DTA method uses algorithmic analysis while LLM method uses language model insights
- Analysis is based on historical query execution statistics
- No actual indexes are created - only recommendations are provided
- Consider database load when running analysis on production systems
