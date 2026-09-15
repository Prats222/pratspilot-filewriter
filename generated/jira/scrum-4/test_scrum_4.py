"""
Jira issue key: SCRUM-4
Jira URL: https://mprateek058.atlassian.net/browse/SCRUM-4
Story summary: Subtask 2.1
Acceptance-criteria list:
- AC-01: Verify the subtask is correctly linked to parent issue SCRUM-2.
- AC-02: Ensure the subtask can be transitioned through the workflow.
Execution requirements: Requires BASE_URL and authentication session.
"""

import os
import pytest
from playwright.sync_api import Page, expect

# Configuration
BASE_URL = os.environ.get("BASE_URL", "https://mprateek058.atlassian.net")

# Note: Selectors below are placeholders and require alignment with the actual Jira DOM structure.

def login(page: Page):
    page.goto(f"{BASE_URL}/login")
    # Implementation of login logic using environment variables would go here

@pytest.fixture(autouse=True)
def setup(page: Page):
    login(page)

def test_tc_scrum_4_001_parent_linkage(page: Page):
    """TC-SCRUM-4-001: Verify parent-child relationship (AC-01)"""
    page.goto(f"{BASE_URL}/browse/SCRUM-4")
    parent_field = page.get_by_test_id("parent-issue-link")
    expect(parent_field).to_contain_text("SCRUM-2")

def test_tc_scrum_4_002_status_transition_in_progress(page: Page):
    """TC-SCRUM-4-002: Verify status transition to In Progress (AC-02)"""
    page.goto(f"{BASE_URL}/browse/SCRUM-4")
    page.get_by_role("button", name="To Do").click()
    page.get_by_role("menuitem", name="In Progress").click()
    expect(page.get_by_test_id("status-field")).to_contain_text("In Progress")

def test_tc_scrum_4_003_subtask_visibility_in_parent(page: Page):
    """TC-SCRUM-4-003: Verify subtask visibility in parent (AC-01)"""
    page.goto(f"{BASE_URL}/browse/SCRUM-2")
    subtask_list = page.get_by_label("Subtasks")
    expect(subtask_list).to_contain_text("SCRUM-4")

def test_tc_scrum_4_004_status_transition_done(page: Page):
    """TC-SCRUM-4-004: Verify transition to Done (AC-02)"""
    page.goto(f"{BASE_URL}/browse/SCRUM-4")
    page.get_by_role("button", name="In Progress").click()
    page.get_by_role("menuitem", name="Done").click()
    expect(page.get_by_test_id("status-field")).to_contain_text("Done")

def test_tc_scrum_4_005_edit_summary(page: Page):
    """TC-SCRUM-4-005: Verify subtask edit capability (AC-02)"""
    page.goto(f"{BASE_URL}/browse/SCRUM-4")
    page.get_by_test_id("summary-field").click()
    page.get_by_placeholder("Summary").fill("Updated Subtask 2.1")
    page.get_by_role("button", name="Save").click()
    expect(page.get_by_test_id("summary-field")).to_contain_text("Updated Subtask 2.1")
