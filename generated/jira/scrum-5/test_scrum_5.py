"""
Jira issue key: SCRUM-5
Jira URL: https://mprateek058.atlassian.net/browse/SCRUM-5
Story summary: Allow users to reset a forgotten password
Acceptance-criteria list:
- AC-01: The login page provides a "Forgot password" option.
- AC-02: The user can submit a registered email address.
- AC-03: The system displays a generic confirmation message after submission.
- AC-04: The user receives a password-reset link through the registered email address.
- AC-05: The reset link can be used only once.
- AC-06: The reset link expires after the configured validity period.
- AC-07: The new password must satisfy the application's password policy.
- AC-08: After a successful reset, the user can sign in with the new password.

Execution requirements: Requires BASE_URL, TEST_USER_EMAIL, VALID_NEW_PASSWORD, INVALID_NEW_PASSWORD environment variables.
"""

import os
import pytest
from playwright.sync_api import Page, expect

# Configuration constants
BASE_URL = os.environ.get("BASE_URL", "https://example.com")
TEST_USER_EMAIL = os.environ.get("TEST_USER_EMAIL")
VALID_NEW_PASSWORD = os.environ.get("VALID_NEW_PASSWORD")
INVALID_NEW_PASSWORD = os.environ.get("INVALID_NEW_PASSWORD")

# Note: Selector names may need alignment with the actual application DOM.

def test_forgot_password_link_visibility(page: Page):
    """TC-SCRUM-5-001: Verify Forgot Password link visibility (AC-01)"""
    page.goto(f"{BASE_URL}/login")
    forgot_link = page.get_by_role("link", name="Forgot password")
    expect(forgot_link).to_be_visible()

def test_submit_valid_registered_email(page: Page):
    """TC-SCRUM-5-002: Submit valid registered email (AC-02, AC-03)"""
    page.goto(f"{BASE_URL}/forgot-password")
    page.get_by_label("Email").fill(TEST_USER_EMAIL)
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_text("If an account exists")).to_be_visible()

def test_one_time_use_of_reset_link(page: Page):
    """TC-SCRUM-5-004: Verify one-time use of reset link (AC-05)"""
    # Requires a valid reset link obtained via email-inbox fixture
    pytest.skip("Requires email-inbox integration to obtain a valid reset link")

@pytest.mark.parametrize("invalid_password", [INVALID_NEW_PASSWORD])
def test_password_policy_enforcement(page: Page, invalid_password):
    """TC-SCRUM-5-006: Validate password policy enforcement (AC-07)"""
    page.goto(f"{BASE_URL}/reset-password?token=dummy_token")
    page.get_by_label("New Password").fill(invalid_password)
    page.get_by_role("button", name="Reset").click()
    expect(page.get_by_text("Password does not meet requirements")).to_be_visible()

def test_successful_password_reset_and_login(page: Page):
    """TC-SCRUM-5-007: Successful password reset and login (AC-08)"""
    pytest.skip("Requires email-inbox integration to obtain a valid reset link")

@pytest.mark.skip(reason="Requires email-inbox integration to verify link expiration")
def test_link_expiration(page: Page):
    """TC-SCRUM-5-005: Verify link expiration (AC-06)"""
    pass
