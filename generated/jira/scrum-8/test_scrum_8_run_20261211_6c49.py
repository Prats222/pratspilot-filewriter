"""Read-only checks for the updated Jira issue SCRUM-8.

Use an authenticated Playwright browser state. Adjust the field locators if
your Jira interface differs. These tests do not write to Jira.
"""

import os
import re

from playwright.sync_api import Page, expect


BASE_URL = os.environ.get("BASE_URL", "https://mprateek058.atlassian.net").rstrip("/")
ISSUE_KEY = "SCRUM-8"


def open_issue_page(page: Page) -> None:
    page.goto(f"{BASE_URL}/browse/{ISSUE_KEY}")


def test_update_summary_and_description(page: Page) -> None:
    """AC-01: the issue displays its updated summary and description."""
    open_issue_page(page)
    summary = page.get_by_role("heading", name="MCP Test Jira Issue - Updated", exact=True)
    expect(summary).to_be_visible()
    description = page.get_by_test_id("issue.views.field.rich-text.description")
    expect(description).to_contain_text("Validate Jira Task update through the MCP workflow.")


def test_update_task_status_transition(page: Page) -> None:
    """AC-01: the issue displays the updated status."""
    open_issue_page(page)
    status = page.get_by_role("button", name=re.compile(r"^Done$", re.I))
    expect(status).to_be_visible()


def test_update_task_priority(page: Page) -> None:
    """AC-01: the issue displays the expected priority."""
    open_issue_page(page)
    priority = page.get_by_text("High", exact=True)
    expect(priority.first).to_be_visible()
