# get_team_members Tool

## Tool Name
`get_team_members`

## Description
Get member usernames of a specific team in an organization. Limited to organizations accessible with current credentials.

## Annotations
- **Title**: Get team members
- **Read Only**: true

## Parameters

### org (required)
- **Type**: string
- **Description**: Organization login (owner) that contains the team.
- **Required**: true

### team_slug (required)
- **Type**: string
- **Description**: Team slug
- **Required**: true

## Input Schema
```json
{
  "properties": {
    "org": {
      "description": "Organization login (owner) that contains the team.",
      "type": "string"
    },
    "team_slug": {
      "description": "Team slug",
      "type": "string"
    }
  },
  "required": [
    "org",
    "team_slug"
  ],
  "type": "object"
}
```

## Return Value Schema
Returns an array of strings (member usernames):

```go
[]string // Array of GitHub usernames
```

## Implementation Details
- Uses GitHub GraphQL API to query team members
- Requires both organization login and team slug parameters
- Queries up to 100 team members
- Returns only the login usernames of team members
- Requires authenticated GitHub GraphQL client with proper organization access

## Usage Notes
- Both `org` and `team_slug` parameters are required
- The organization must be accessible with the current credentials
- The authenticated user must have permission to view team membership
- Team slug is the URL-friendly version of the team name
- The tool is marked as read-only and safe to use without side effects
- Returns an empty array if the team has no members or if access is denied

## GraphQL Query Structure
The tool uses this GraphQL query structure:
```graphql
query($org: String!, $teamSlug: String!) {
  organization(login: $org) {
    team(slug: $teamSlug) {
      members(first: 100) {
        nodes {
          login
        }
      }
    }
  }
}
```

## Error Handling
- Returns error if organization doesn't exist or isn't accessible
- Returns error if team doesn't exist within the organization
- Returns error if authenticated user lacks permission to view team members
