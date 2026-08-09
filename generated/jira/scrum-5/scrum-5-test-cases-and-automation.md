# SCRUM-5 – Implement user login functionality

## Jira Story
- **Key**: SCRUM-5
- **URL**: https://jira.example.com/browse/SCRUM-5
- **Summary**: Implement user login functionality
- **Description**: As a registered user, I want to log into the application so that I can access personalized features.

## Acceptance Criteria
| ID | Criterion |
|----|-----------|
| AC-01 | The login page must have fields for username and password. |
| AC-02 | Users can log in with valid credentials and are redirected to the dashboard. |
| AC-03 | Invalid credentials display an appropriate error message. |
| AC-04 | The password field must mask input characters. |
| AC-05 | After three consecutive failed login attempts, the account is locked for 15 minutes. |
| AC-06 | The login page must be accessible via keyboard navigation and screen readers. |
| AC-07 | The login page must be responsive on desktop, tablet, and mobile devices. |

## Assumptions
- The application has a pre-existing user account with username 'testuser' and password 'Test@1234'.
- The lockout duration (15 minutes) is enforced server‑side and the UI shows a generic lockout message.
- The dashboard URL after successful login is '/dashboard'.
- The login page URL is '/login' and is reachable without authentication.
- Browser used for manual testing supports standard HTML5 input types.

## Manual Test Cases
| Test Case ID | Title | Priority | Test Type | Preconditions | Test Data | Steps | Expected Results | Acceptance Criteria | Automation Candidate |
|--------------|-------|----------|-----------|----------------|-----------|-------|------------------|---------------------|----------------------|
| TC-SCRUM-5-001 | Verify presence of username and password fields on login page | Critical | Functional | User is on the login page (URL: /login). | {"username_field": "Present", "password_field": "Present"} | 1. Open a web browser and navigate to /login.\n2. Inspect the page for an input element labeled 'Username' and an input element labeled 'Password'. | 1. Login page loads successfully.\n2. Both fields are visible and enabled. | AC-01 | true |
| TC-SCRUM-5-002 | Successful login with valid credentials redirects to dashboard | Critical | Functional | User account 'testuser' with password 'Test@1234' exists.\nUser is on the login page. | {"username": "testuser", "password": "Test@1234"} | 1. Enter 'testuser' into the username field.\n2. Enter 'Test@1234' into the password field.\n3. Click the 'Login' button. | 1. Username field contains 'testuser'.\n2. Password field contains masked characters.\n3. Authentication succeeds and user is redirects to dashboard