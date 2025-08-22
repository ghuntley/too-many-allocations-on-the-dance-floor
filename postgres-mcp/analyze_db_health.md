# analyze_db_health

Analyzes database health for specified components.

## Description

Performs comprehensive database health analysis across multiple categories including indexes, connections, vacuum operations, sequences, replication, buffer cache performance, and constraints. Provides actionable insights to maintain optimal database performance and prevent issues.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `health_type` | string | No | Comma-separated list of health check types or single type (default: "all") |

### Available Health Check Types

- `index` - checks for invalid, duplicate, and bloated indexes
- `connection` - checks the number of connections and their utilization
- `vacuum` - checks vacuum health for transaction id wraparound
- `sequence` - checks sequences at risk of exceeding their maximum value
- `replication` - checks replication health including lag and slots
- `buffer` - checks for buffer cache hit rates for indexes and tables
- `constraint` - checks for invalid constraints
- `all` - runs all available health checks

## Example Usage

```json
{
  "health_type": "all"
}
```

```json
{
  "health_type": "index,connection,vacuum"
}
```

```json
{
  "health_type": "buffer"
}
```

## Return Schema

Returns a comprehensive text report containing:

- Health status for each requested component
- Identified issues and their severity levels
- Recommended actions for resolution
- Performance metrics and statistics
- Warning indicators for potential problems
- System resource utilization insights

## Tool Properties

- **Title**: Analyze database health
- **Read-only**: Yes (diagnostic only)
- **Type**: DIAGNOSTIC operation

## Notes

- All health checks are read-only diagnostic operations
- Some checks may require specific PostgreSQL extensions or permissions
- Buffer cache analysis requires sufficient database activity for meaningful results
- Replication checks only apply to databases with replication configured
- Regular health monitoring helps prevent performance degradation and system issues
- Consider running during low-activity periods for comprehensive analysis
