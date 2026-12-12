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

Execution requirements:
- Requires environment variables: BASE_URL, TEST_USER_EMAIL, VALID_NEW_PASSWORD, INVALID_NEW_PASSWORD
"""

import os
import pytest
from playwright.sync_api import Page, expect

# Configuration constants
BASE_URL = os.environ.get("BASE_URL", "https://example.com")
TEST_USER_EMAIL = os.environ.get("TEST_USER_EMAIL")
VALID_NEW_PASSWORD = os.environ.get("VALID_NEW_PASSWORD")
INVALID_NEW_PASSWORD = os.environ.get("INVALID_NEW_PASSWORD")

# Note: Selectors below may need alignment with the actual application DOM.

def test_forgot_password_link_visibility(page: Page):
    """TC-SCRUM-5-001: Verify Forgot Password link visibility (AC-01)"""
    page.goto(f"{BASE_URL}/login")
    forgot_link = page.get_by_role("link", name="Forgot password")
    expect(forgot_link).to_be_visible()

def test_generic_confirmation_message(page: Page):
    """TC-SCRUM-5-002: Verify generic confirmation message (AC-02, AC-03)"""
    page.goto(f"{BASE_URL}/forgot-password")
    page.get_by_label("Email").fill(TEST_USER_EMAIL)
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_text("If an account exists")).to_be_visible()

@pytest.mark.skip(reason="Requires email-inbox integration to verify receipt of reset link")
def test_receipt_of_password_reset_link(page: Page):
    """TC-SCRUM-5-003: Verify receipt of password reset link (AC-04)"""
    pass

@pytest.mark.skip(reason="Requires email-inbox integration to obtain valid reset link")
def test_reset_link_single_use(page: Page):
    """TC-SCRUM-5-004: Verify reset link single-use behavior (AC-05)"""
    pass

@pytest.mark.skip(reason="Requires infrastructure to simulate expired link")
def test_reset_link_expiration(page: Page):
    """TC-SCRUM-5-005: Verify reset link expiration (AC-06)"""
    pass

def test_password_policy_enforcement(page: Page):
    """TC-SCRUM-5-006: Verify password policy enforcement (AC-07)"""
    # Assuming user is already on the reset password form via a valid token
    page.goto(f"{BASE_URL}/reset-password?token=dummy")
    page.get_by_label("New Password").fill(INVALID_NEW_PASSWORD)
    page.get_by_role("button", name="Update Password").click()
    expect(page.get_by_text("Password does not meet requirements")).to_be_visible()

def test_successful_login_with_new_password(page: Page):
    """TC-SCRUM-5-007: Verify successful login with new password (AC-08)"""
    page.goto(f"{BASE_URL}/login")
    page.get_by_label("Email").fill(TEST_USER_EMAIL)
    page.get_by_label("Password").fill(VALID_NEW_PASSWORD)
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(f"{BASE_URL}/dashboard")
