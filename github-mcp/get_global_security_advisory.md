# get_global_security_advisory

## Description
Get a global security advisory by its GitHub Security Advisory ID.

## Parameters

### Required Parameters
- **ghsaId** (string): GitHub Security Advisory ID (format: GHSA-xxxx-xxxx-xxxx)

### Optional Parameters
None

## Example Usage

```json
{
  "tool": "get_global_security_advisory",
  "arguments": {
    "ghsaId": "GHSA-jfh8-c2jp-5v3q"
  }
}
```

```json
{
  "tool": "get_global_security_advisory", 
  "arguments": {
    "ghsaId": "GHSA-33f9-j839-rf8h"
  }
}
```

## Return Schema
Returns a single GitHub Security Advisory object with the following structure:

```json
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
```

## Notes
- This is a read-only operation
- Returns detailed information about a specific security advisory
- The GHSA ID must follow the format GHSA-xxxx-xxxx-xxxx
- Provides comprehensive vulnerability information including affected packages, CVSS scores, and CWE classifications
