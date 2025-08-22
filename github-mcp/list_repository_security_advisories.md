# list_repository_security_advisories

## Description
List repository security advisories for a specific GitHub repository.

## Parameters

### Required Parameters
- **owner** (string): The owner of the repository
- **repo** (string): The name of the repository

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
  "tool": "list_repository_security_advisories",
  "arguments": {
    "owner": "github",
    "repo": "github-mcp-server"
  }
}
```

```json
{
  "tool": "list_repository_security_advisories",
  "arguments": {
    "owner": "facebook",
    "repo": "react",
    "state": "published",
    "sort": "updated",
    "direction": "desc"
  }
}
```

## Return Schema
Returns a JSON array of repository security advisory objects with the following structure:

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
- Returns advisories specifically created for the given repository
- Supports filtering by advisory state (triage, draft, published, closed)
- Results can be sorted by creation date, update date, or publish date
- Includes credit information for contributors to the advisory
