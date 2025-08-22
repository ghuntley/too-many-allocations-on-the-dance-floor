# get_me Tool

## Tool Name
`get_me`

## Description
Get details of the authenticated GitHub user. Use this when a request is about the user's own profile for GitHub. Or when information is missing to build other tool calls.

## Annotations
- **Title**: Get my user profile
- **Read Only**: true

## Parameters
This tool takes no parameters.

## Input Schema
```json
{
  "properties": {},
  "type": "object"
}
```

## Return Value Schema
Returns a `MinimalUser` object with `UserDetails`:

```go
type MinimalUser struct {
    Login      string       `json:"login"`
    ID         int64        `json:"id"`
    ProfileURL string       `json:"profile_url"`
    AvatarURL  string       `json:"avatar_url"`
    Details    *UserDetails `json:"details,omitempty"`
}

type UserDetails struct {
    Name              string    `json:"name,omitempty"`
    Company           string    `json:"company,omitempty"`
    Blog              string    `json:"blog,omitempty"`
    Location          string    `json:"location,omitempty"`
    Email             string    `json:"email,omitempty"`
    Hireable          bool      `json:"hireable,omitempty"`
    Bio               string    `json:"bio,omitempty"`
    TwitterUsername   string    `json:"twitter_username,omitempty"`
    PublicRepos       int       `json:"public_repos"`
    PublicGists       int       `json:"public_gists"`
    Followers         int       `json:"followers"`
    Following         int       `json:"following"`
    CreatedAt         time.Time `json:"created_at"`
    UpdatedAt         time.Time `json:"updated_at"`
    PrivateGists      int       `json:"private_gists,omitempty"`
    TotalPrivateRepos int64     `json:"total_private_repos,omitempty"`
    OwnedPrivateRepos int64     `json:"owned_private_repos,omitempty"`
}
```

## Implementation Details
- Uses GitHub REST API `Users.Get(ctx, "")` to fetch authenticated user details
- Returns a minimal user representation instead of the full GitHub user object
- Requires authenticated GitHub client with proper credentials
- No parameters required - automatically uses the authenticated user context

## Usage Notes
- This tool is designed for getting the current authenticated user's profile information
- Use when you need information about the user's own GitHub profile
- Use when information is missing to build other tool calls that require user context
- The tool is marked as read-only and safe to use without side effects
