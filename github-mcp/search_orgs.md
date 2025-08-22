# search_orgs

## Description
Find GitHub organizations by name, location, or other organization metadata. Ideal for discovering companies, open source foundations, or teams.

## Parameters

### Required Parameters
- **query** (string): Organization search query. Examples: 'microsoft', 'location:california', 'created:>=2025-01-01'. Search is automatically scoped to type:org.

### Optional Parameters
- **sort** (string): Sort field by category
  - Allowed values: `followers`, `repositories`, `joined`
- **order** (string): Sort order
  - Allowed values: `asc`, `desc`
- **page** (integer): Page number for pagination (default: 1)
- **per_page** (integer): Number of results per page (default: 30, max: 100)

## Example Usage

```json
{
  "tool": "search_orgs",
  "arguments": {
    "query": "microsoft"
  }
}
```

```json
{
  "tool": "search_orgs", 
  "arguments": {
    "query": "location:california",
    "sort": "repositories",
    "order": "desc"
  }
}
```

```json
{
  "tool": "search_orgs",
  "arguments": {
    "query": "created:>=2020-01-01",
    "sort": "joined",
    "order": "desc",
    "per_page": 25
  }
}
```

## Return Schema
Returns a minimal search result object with the following structure:

```json
{
  "total_count": "integer",
  "incomplete_results": "boolean", 
  "items": [
    {
      "login": "string",
      "id": "integer",
      "profile_url": "string",
      "avatar_url": "string",
      "details": {
        "name": "string",
        "company": "string",
        "blog": "string",
        "location": "string",
        "email": "string",
        "description": "string",
        "public_repos": "integer",
        "public_gists": "integer",
        "followers": "integer",
        "following": "integer",
        "created_at": "ISO 8601 datetime",
        "updated_at": "ISO 8601 datetime"
      }
    }
  ]
}
```

## Query Syntax Examples

### Basic Queries
- `"github"` - Search for organizations with "github" in name or login
- `"microsoft"` - Search for Microsoft-related organizations
- `"apache"` - Search for Apache-related organizations

### Location-based Queries
- `"location:california"` - Organizations in California
- `"location:\"san francisco\""` - Organizations in San Francisco (quoted for spaces)
- `"location:germany"` - Organizations in Germany

### Activity-based Queries
- `"followers:>1000"` - Organizations with more than 1000 followers
- `"followers:100..1000"` - Organizations with 100 to 1000 followers  
- `"repos:>100"` - Organizations with more than 100 public repositories
- `"created:>=2020-01-01"` - Organizations created after January 1, 2020
- `"created:<2015-01-01"` - Organizations created before 2015

### Combination Queries
- `"apache location:california repos:>50"` - Apache organizations in California with many repos
- `"foundation followers:>500"` - Foundations with significant followers

## Notes
- This is a read-only operation
- Search is automatically scoped to `type:org` (individual users are excluded)
- Results are returned in a minimal format to reduce payload size
- Supports GitHub's full organization search syntax
- The `details` field in results may be optional and contain additional organization profile information
- Useful for discovering companies, open source foundations, development teams, and community organizations
- Rate limits apply as per GitHub's search API limitations
