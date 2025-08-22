# list_org_repository_security_advisories

## Description
List repository security advisories for all repositories within a GitHub organization.

## Parameters

### Required Parameters
- **org** (string): The organization login

### Optional Parameters
- **direction** (string): Sort direction
  - Allowed values: `asc`, `desc`
- **sort** (string): Sort field
  - Allowed values: `created`, `updated`, `published`
- **state** (string): Filter by advisory state
  - Allowed values: `triage`, `draft`, `published`, `closed`

## Example Usage

```json
{
  "tool": "list_org_repository_security_advisories",
  "arguments": {
    "org": "github"
  }
}
```

```json
{
  "tool": "list_org_repository_security_advisories",
  "arguments": {
    "org": "microsoft",
    "state": "published",
    "sort": "updated",
    "direction": "desc"
  }
}
```

## Return Schema
Returns a JSON array of repository security advisory objects from across all repositories in the organization:

```json
[
  {
    "ghsa_id": "string",
    "cve_id": "string", 
    "url": "string",
    "html_url": "string",
    "summary": "string",
    "description": "string",
    "type": "reviewed|malware|unreviewed",
    "severity": "unknown|low|medium|high|critical",
    "identifiers": [
      {
        "value": "string",
        "type": "GHSA|CVE"
      }
    ],
    "references": [
      {
        "url": "string"
      }
    ],
    "published_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime",
    "closed_at": "ISO 8601 datetime",
    "withdrawn_at": "ISO 8601 datetime",
    "submission": {
      "accepted": "boolean"
    },
    "vulnerabilities": [
      {
        "package": {
          "ecosystem": "string",
          "name": "string"
        },
        "severity": "string",
        "vulnerable_version_range": "string",
        "first_patched_version": {
          "identifier": "string"
        },
        "vulnerable_functions": ["string"]
      }
    ],
    "cvss": {
      "vector_string": "string",
      "score": "number"
    },
    "cwes": [
      {
        "cwe_id": "string",
        "name": "string"
      }
    ],
    "credits": [
      {
        "user": {
          "login": "string",
          "id": "integer",
          "html_url": "string"
        },
        "type": "analyst|finder|reporter|coordinator|remediation_developer|remediation_reviewer|remediation_verifier|tool|sponsor|other"
      }
    ]
  }
]
```

## Notes
- This is a read-only operation
- Aggregates security advisories from all repositories within the specified organization
- Useful for security teams to get an organization-wide view of security advisories
- Supports the same filtering and sorting options as repository-specific advisory listing
- Requires appropriate permissions to access the organization's repositories
- Results include advisories from both public and private repositories (if accessible)
