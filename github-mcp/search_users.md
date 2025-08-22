# search_users

## Description
Find GitHub users by username, real name, or other profile information. Useful for locating developers, contributors, or team members.

## Parameters

### Required Parameters
- **query** (string): User search query. Examples: 'john smith', 'location:seattle', 'followers:>100'. Search is automatically scoped to type:user.

### Optional Parameters
- **sort** (string): Sort users by number of followers or repositories, or when the person joined GitHub
  - Allowed values: `followers`, `repositories`, `joined`
- **order** (string): Sort order
  - Allowed values: `asc`, `desc`
- **page** (integer): Page number for pagination (default: 1)
- **per_page** (integer): Number of results per page (default: 30, max: 100)

## Example Usage

```json
{
  "tool": "search_users",
  "arguments": {
    "query": "john smith"
  }
}
```

```json
{
  "tool": "search_users",
  "arguments": {
    "query": "location:seattle followers:>100",
    "sort": "followers",
    "order": "desc"
  }
}
```

```json
{
  "tool": "search_users",
  "arguments": {
    "query": "language:javascript",
    "sort": "repositories",
    "order": "desc",
    "per_page": 50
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
        "bio": "string",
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
- `"octocat"` - Search for users with "octocat" in username or name
- `"tom fullname:tom+preston-werner"` - Search by full name
- `"john in:login"` - Search only in usernames
- `"smith in:fullname"` - Search only in full names

### Location-based Queries  
- `"location:san+francisco"` - Users in San Francisco
- `"location:germany"` - Users in Germany
- `"location:\"new york\""` - Users in New York (quoted for spaces)

### Activity-based Queries
- `"followers:>1000"` - Users with more than 1000 followers
- `"followers:500..1000"` - Users with 500 to 1000 followers
- `"repos:>50"` - Users with more than 50 public repositories
- `"created:<2020-01-01"` - Users who joined before 2020

### Programming Language Queries
- `"language:javascript"` - Users who code in JavaScript
- `"language:python language:java"` - Users who code in Python OR Java

### Combination Queries
- `"tom location:san+francisco followers:>100"` - Complex search combining multiple criteria

## Notes
- This is a read-only operation
- Search is automatically scoped to `type:user` (organizations are excluded)
- Results are returned in a minimal format to reduce payload size
- Supports GitHub's full user search syntax
- The `details` field in results may be optional and contain additional user profile information
- Rate limits apply as per GitHub's search API limitations
