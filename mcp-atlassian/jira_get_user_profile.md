# jira_get_user_profile

Retrieve comprehensive profile information for a specific Jira user including contact details and account status.

## Parameters

- **user_identifier** (string): Identifier for the user (e.g., email address 'user@example.com', username 'johndoe', account ID 'accountid:...', or key for Server/DC).

## Returns

JSON string representing the Jira user profile object with the following properties:
- accountId: Unique account identifier
- emailAddress: User's email address
- displayName: User's full display name
- active: Whether the user account is active
- timeZone: User's timezone setting
- locale: User's locale/language preference
- avatarUrls: URLs for user avatar images in various sizes
- accountType: Type of account (atlassian, app, customer, etc.)

## Examples

Get user profile by email:
```
jira_get_user_profile("user@example.com")
```

Get user profile by username:
```
jira_get_user_profile("johndoe")
```

Get user profile by account ID:
```
jira_get_user_profile("accountid:557058:f58131cb-b67d-43c7-b30d-6b58d40bd077")
```

Common use cases:
- Validating user existence before assignment operations
- Building user selection and assignment interfaces
- Retrieving user contact information for notifications
- Auditing user access and account status
- Populating user directories and contact lists

## Tags

jira, read

## Notes

- Returns error object if user is not found or access is restricted
- Email addresses may be restricted based on privacy settings
- Account IDs are the preferred identifier for Jira Cloud
- User profile data respects privacy and permission settings
