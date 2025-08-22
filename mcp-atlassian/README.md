# MCP Atlassian Server

The MCP Atlassian server provides tools for interacting with Atlassian Confluence and Jira services through the Model Context Protocol (MCP).

## Overview

This server combines both Confluence and Jira functionality into a single MCP server, allowing you to:

- Search, read, and manage Confluence pages and content
- Query, update, and manage Jira issues, projects, and workflows
- Create links between issues and external resources
- Manage sprints and agile workflows

## Tools Summary

### Confluence Tools (11 total)
- **Read Operations**: Search content, get pages, retrieve comments/labels, list child pages, search users
- **Write Operations**: Create/update/delete pages, add comments/labels

### Jira Tools (24 total)
- **Read Operations**: Get issues/projects, search with JQL, retrieve transitions/worklogs/attachments, manage agile boards/sprints
- **Write Operations**: Create issue links, transition issues, create/update sprints, manage project versions

## Configuration

The server supports:
- API tokens, PAT tokens, and OAuth 2.0 authentication  
- Project and space filtering via environment variables
- Read-only mode to disable write operations
- Tool filtering to enable only specific tools

## Architecture

Built using the FastMCP framework with:
- **Mixins**: Functionality split into focused mixins extending base clients
- **Models**: All data structures extend `ApiModel` base class  
- **Tool Tags**: Each tool is tagged as "confluence"/"jira" and "read"/"write"

## Usage

Tools follow the naming pattern `{service}_{action}` (e.g., `confluence_search`, `jira_get_issue`).

For detailed information on each tool, see the individual `.md` files in this directory.
