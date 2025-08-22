# jira_download_attachments

Download all attachments from a Jira issue to a specified local directory.

## Parameters

- **issue_key** (string): Jira issue key (e.g., 'PROJ-123')
- **target_dir** (string): Directory where attachments should be saved

## Returns

JSON string indicating the result of the download operation with the following information:
- success: Whether the operation completed successfully
- downloaded: List of successfully downloaded files with names and sizes
- skipped: List of files that were skipped (if any)
- errors: List of any errors encountered during download
- totalFiles: Total number of attachment files processed
- totalSize: Total size of downloaded files

## Examples

Download attachments to a specific directory:
```
jira_download_attachments("PROJ-123", "/home/user/downloads")
```

Download to current working directory:
```
jira_download_attachments("PROJ-123", ".")
```

Common use cases:
- Backing up issue attachments for archival purposes
- Processing attached documents and files locally
- Extracting images, diagrams, or documents for analysis
- Migrating attachments between systems
- Creating local copies of important project artifacts

## Tags

jira, read

## Notes

- Creates target directory if it doesn't exist
- Preserves original filenames when possible
- Handles duplicate filenames by adding numeric suffixes
- Large files may take time to download depending on connection
- Respects attachment permissions and access restrictions
