import pytest

from playwright.sync_api import sync_playwright

from config.settings import HEADLESS, DEFAULT_TIMEOUT
from utils.api_client import APIClient


# API bağlantısı
@pytest.fixture
def api_client():
    client = APIClient()

    yield client

    client.session.close()


# Tarayıcı
@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=HEADLESS
        )

        yield browser

        browser.close()


# Her test için yeni tarayıcı oturumu
@pytest.fixture
def browser_context(browser):
    context = browser.new_context()

    yield context

    context.close()


# Her test için yeni sayfa
@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()

    page.set_default_timeout(DEFAULT_TIMEOUT)

    yield page

    page.close()