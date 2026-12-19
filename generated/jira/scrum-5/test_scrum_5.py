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

# Note: Selectors below may need alignment with the actual application DOM

def test_forgot_password_link_visibility(page: Page):
    """TC-SCRUM-5-001: Verify Forgot Password link visibility (AC-01)"""
    page.goto(f"{BASE_URL}/login")
    forgot_link = page.get_by_role("link", name="Forgot password")
    expect(forgot_link).to_be_visible()

def test_submit_valid_registered_email(page: Page):
    """TC-SCRUM-5-002: Submit valid registered email (AC-02, AC-03)"""
    page.goto(f"{BASE_URL}/login")
    page.get_by_role("link", name="Forgot password").click()
    page.get_by_label("Email").fill(TEST_USER_EMAIL)
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_text("If an account exists")).to_be_visible()

@pytest.mark.skip(reason="Requires email-inbox integration to extract reset link")
def test_verify_receipt_of_reset_link(page: Page):
    """TC-SCRUM-5-003: Verify receipt of reset link (AC-04)"""
    pass

def test_verify_one_time_use_of_reset_link(page: Page):
    """TC-SCRUM-5-004: Verify one-time use of reset link (AC-05)"""
    # Logic assumes navigation to a reset page via a valid token
    page.goto(f"{BASE_URL}/reset-password?token=valid_token")
    page.get_by_label("New Password").fill(VALID_NEW_PASSWORD)
    page.get_by_role("button", name="Reset").click()
    # Attempt reuse
    page.goto(f"{BASE_URL}/reset-password?token=valid_token")
    expect(page.get_by_text("Link expired or invalid")).to_be_visible()

@pytest.mark.skip(reason="Requires infrastructure to simulate time-based expiration")
def test_verify_reset_link_expiration(page: Page):
    """TC-SCRUM-5-006: Verify reset link expiration (AC-06)"""
    pass

def test_validate_password_policy_enforcement(page: Page):
    """TC-SCRUM-5-006: Validate password policy enforcement (AC-07)"""
    page.goto(f"{BASE_URL}/reset-password?token=valid_token")
    page.get_by_label("New Password").fill(INVALID_NEW_PASSWORD)
    page.get_by_role("button", name="Reset").click()
    expect(page.get_by_text("Password does not meet requirements")).to_be_visible()

def test_verify_successful_login_after_reset(page: Page):
    """TC-SCRUM-5-007: Verify successful login after reset (AC-08)"""
    page.goto(f"{BASE_URL}/login")
    page.get_by_label("Email").fill(TEST_USER_EMAIL)
    page.get_by_label("Password").fill(VALID_NEW_PASSWORD)
    page.get_by_role("button", name="Sign In").click()
    expect(page).to_have_url(f"{BASE_URL}/dashboard")
