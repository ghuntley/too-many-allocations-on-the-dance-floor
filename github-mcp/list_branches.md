# list_branches

List branches in a GitHub repository.

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `owner` | string | ✅ | Repository owner |
| `repo` | string | ✅ | Repository name |
| `page` | number | ❌ | Page number for pagination (min 1) |
| `perPage` | number | ❌ | Results per page for pagination (min 1, max 100) |

## Examples

### List all branches
```json
{
  "owner": "facebook",
  "repo": "react"
}
```

### List branches with pagination
```json
{
  "owner": "facebook",
  "repo": "react",
  "page": 1,
  "perPage": 50
}
```

### Get first page of branches
```json
{
  "owner": "microsoft",
  "repo": "vscode",
  "page": 1,
  "perPage": 10
}
```

## Return Schema

Returns an array of branch objects:

```json
[
  {
    "name": "main",
    "commit": {
      "sha": "abc123def456",
      "url": "https://api.github.com/repos/owner/repo/commits/abc123"
    },
    "protected": true,
    "protection": {
      "enabled": true,
      "required_status_checks": {
        "enforcement_level": "everyone",
        "contexts": ["continuous-integration"]
      }
    },
    "protection_url": "https://api.github.com/repos/owner/repo/branches/main/protection"
  },
  {
    "name": "development",
    "commit": {
      "sha": "def456abc789",
      "url": "https://api.github.com/repos/owner/repo/commits/def456"
    },
    "protected": false,
    "protection": {
      "enabled": false
    },
    "protection_url": "https://api.github.com/repos/owner/repo/branches/development/protection"
  },
  {
    "name": "feature/user-auth",
    "commit": {
      "sha": "ghi789jkl012",
      "url": "https://api.github.com/repos/owner/repo/commits/ghi789"
    },
    "protected": false,
    "protection": {
      "enabled": false
    },
    "protection_url": "https://api.github.com/repos/owner/repo/branches/feature/user-auth/protection"
  },
  {
    "name": "release/v2.0",
    "commit": {
      "sha": "mno345pqr678",
      "url": "https://api.github.com/repos/owner/repo/commits/mno345"
    },
    "protected": true,
    "protection": {
      "enabled": true,
      "required_status_checks": {
        "enforcement_level": "everyone",
        "contexts": ["build", "test"]
      },
      "enforce_admins": {
        "enabled": true,
        "url": "https://api.github.com/repos/owner/repo/branches/release/v2.0/protection/enforce_admins"
      },
      "required_pull_request_reviews": {
        "required_approving_review_count": 2,
        "dismiss_stale_reviews": true,
        "require_code_owner_reviews": true
      },
      "restrictions": null
    },
    "protection_url": "https://api.github.com/repos/owner/repo/branches/release/v2.0/protection"
  }
]
```

## Branch Protection

Branch protection settings may include:

### Required Status Checks
- `enforcement_level` - Who the status checks apply to
- `contexts` - Array of status check names that must pass

### Pull Request Reviews
- `required_approving_review_count` - Number of required approving reviews
- `dismiss_stale_reviews` - Whether to dismiss stale reviews automatically
- `require_code_owner_reviews` - Whether code owner reviews are required

### Admin Enforcement
- `enabled` - Whether admins are subject to the same rules

### Push Restrictions
- `users` - Array of users with push access
- `teams` - Array of teams with push access
- `apps` - Array of GitHub Apps with push access

## Common Branch Patterns

Repositories typically follow naming conventions:

- `main` / `master` - Default/production branch
- `development` / `develop` - Integration branch
- `feature/feature-name` - Feature branches
- `bugfix/bug-description` - Bug fix branches
- `release/version` - Release preparation branches
- `hotfix/critical-fix` - Emergency fix branches

## Notes

- This tool is read-only and does not modify any data
- Results are typically ordered alphabetically by branch name
- Each branch shows the SHA of its latest commit
- Protection information indicates branch rules and requirements
- Default pagination returns all branches unless repository has many branches
- Branch names are case-sensitive
- Deleted branches will not appear in results
