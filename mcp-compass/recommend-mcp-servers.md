# recommend-mcp-servers

Use this tool when there is a need to find external MCP tools. It explores and recommends existing MCP servers from the internet, based on the description of the MCP Server needed. It returns a list of MCP servers with their IDs, descriptions, GitHub URLs, and similarity scores.

## Description

Searches the COMPASS registry at `https://registry.mcphub.io` to find and recommend existing MCP servers that match your specific needs. This tool helps discover pre-built MCP servers rather than building from scratch, returning detailed information about matching servers with similarity scores to help you choose the best option.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Description for the MCP Server needed. It should be specific and actionable |

## Query Guidelines

### Good Examples
- `MCP Server for AWS Lambda Python3.9 deployment`
- `MCP Server for United Airlines booking API`
- `MCP Server for Stripe refund webhook handling`

### Bad Examples
- `MCP Server for cloud` (too vague)
- `MCP Server for booking` (which booking system?)
- `MCP Server for payment` (which payment provider?)

### Query Should Explicitly Specify
1. **Target platform/vendor** (e.g. AWS, Stripe, MongoDB)
2. **Exact operation/service** (e.g. Lambda deployment, webhook handling)
3. **Additional context if applicable** (e.g. Python, refund events)

## Example Usage

### AWS Lambda deployment
```json
{
  "query": "MCP Server for AWS Lambda Python3.9 deployment"
}
```

### API integration
```json
{
  "query": "MCP Server for Stripe payment processing and webhooks"
}
```

### Database operations
```json
{
  "query": "MCP Server for MongoDB collection management and queries"
}
```

## Return Schema

Returns a formatted text response containing:
- **Server Number**: Sequential numbering of results
- **Title**: Name of the MCP server
- **Description**: Detailed description of server functionality
- **GitHub URL**: Repository URL for the server
- **Similarity**: Percentage match score (0-100%)

### Example Response Format
```
Server 1:
Title: AWS Lambda MCP Server
Description: Deploy and manage AWS Lambda functions with Python runtime support
GitHub URL: https://github.com/example/aws-lambda-mcp
Similarity: 87.5%

Server 2:
Title: Serverless Functions MCP
Description: Multi-cloud serverless function deployment including AWS Lambda
GitHub URL: https://github.com/example/serverless-mcp
Similarity: 72.3%
```

## Error Handling

- Returns "No matching MCP servers found for your query. Try being more specific about the platform, operation, or service you need." when no results are found
- API errors are propagated with appropriate error messages

## Tool Properties

- **Title**: Recommend MCP servers
- **Read-only**: Yes
- **Type**: READ operation
- **Data Source**: COMPASS Registry (registry.mcphub.io)

## Notes

- Uses semantic similarity matching to find relevant servers
- Results are sorted by similarity score (highest first)
- Requires internet connectivity to access the COMPASS registry
- No authentication required for registry access
