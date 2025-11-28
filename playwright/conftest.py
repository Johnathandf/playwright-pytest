import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Configure browser to run in headed mode for visual debugging"""
    return {
        **browser_type_launch_args,
        "headless": False,
    }

