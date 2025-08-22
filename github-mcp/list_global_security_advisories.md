# list_global_security_advisories

## Description
List global security advisories from GitHub.

## Parameters

### Required Parameters
None

### Optional Parameters

- **ghsaId** (string): Filter by GitHub Security Advisory ID (format: GHSA-xxxx-xxxx-xxxx)
- **type** (string): Advisory type
  - Allowed values: `reviewed`, `malware`, `unreviewed`
  - Default: `reviewed`
- **cveId** (string): Filter by CVE ID
- **ecosystem** (string): Filter by package ecosystem
  - Allowed values: `actions`, `composer`, `erlang`, `go`, `maven`, `npm`, `nuget`, `other`, `pip`, `pub`, `rubygems`, `rust`
- **severity** (string): Filter by severity
  - Allowed values: `unknown`, `low`, `medium`, `high`, `critical`
- **cwes** (array of strings): Filter by Common Weakness Enumeration IDs (e.g. ["79", "284", "22"])
- **isWithdrawn** (boolean): Whether to only return withdrawn advisories
- **affects** (string): Filter advisories by affected package or version (e.g. "package1,package2@1.0.0")
- **published** (string): Filter by publish date or date range (ISO 8601 date or range)
- **updated** (string): Filter by update date or date range (ISO 8601 date or range)
- **modified** (string): Filter by publish or update date or date range (ISO 8601 date or range)

## Example Usage

```json
{
  "tool": "list_global_security_advisories",
  "arguments": {
    "severity": "critical",
    "ecosystem": "npm",
    "isWithdrawn": false
  }
}
```

```json
{
  "tool": "list_global_security_advisories",
  "arguments": {
    "cveId": "CVE-2021-44228",
    "affects": "log4j"
  }
}
```

## Return Schema
Returns a JSON array of GitHub Security Advisory objects with the following structure:

```json
[
  {
    "ghsa_id": "string",
    "cve_id": "string",
    "url": "string", 
    "html_url": "string",
    "repository_advisory_url": "string",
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
    "github_reviewed_at": "ISO 8601 datetime",
    "nvd_published_at": "ISO 8601 datetime",
    "withdrawn_at": "ISO 8601 datetime",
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
    ]
  }
]
```

## Notes
- Results are returned in JSON format
- This is a read-only operation
- Provides comprehensive filtering options for security advisories across all GitHub repositories
- Supports date range filtering using ISO 8601 format
