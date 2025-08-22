# get_teams Tool

## Tool Name
`get_teams`

## Description
Get details of the teams the user is a member of. Limited to organizations accessible with current credentials.

## Annotations
- **Title**: Get teams
- **Read Only**: true

## Parameters

### user (optional)
- **Type**: string
- **Description**: Username to get teams for. If not provided, uses the authenticated user.
- **Required**: false

## Input Schema
```json
{
  "properties": {
    "user": {
      "description": "Username to get teams for. If not provided, uses the authenticated user.",
      "type": "string"
    }
  },
  "type": "object"
}
```

## Return Value Schema
Returns an array of `OrganizationTeams`:

```go
type OrganizationTeams struct {
    Org   string     `json:"org"`
    Teams []TeamInfo `json:"teams"`
}

type TeamInfo struct {
    Name        string `json:"name"`
    Slug        string `json:"slug"`
    Description string `json:"description"`
}
```

## Implementation Details
- Uses GitHub GraphQL API to efficiently query organizations and teams
- If no `user` parameter provided, first calls REST API to get authenticated user's login
- Queries up to 100 organizations per user
- Queries up to 100 teams per organization where the user is a member
- Filters teams using `userLogins` parameter in the GraphQL query
- Requires authenticated GitHub GraphQL client with proper credentials

## Usage Notes
- This tool returns teams the specified user is a member of
- Limited to organizations that are accessible with the current credentials
- If user parameter is omitted, returns teams for the authenticated user
- The tool is marked as read-only and safe to use without side effects
- Results are organized by organization, with each organization containing its teams

## GraphQL Query Structure
The tool uses this GraphQL query structure:
```graphql
query($login: String!) {
  user(login: $login) {
    organizations(first: 100) {
      nodes {
        login
        teams(first: 100, userLogins: [$login]) {
          nodes {
            name
            slug
            description
          }
        }
      }
    }
  }
}
```
