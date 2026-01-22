import re
from playwright.sync_api import expect
import logging

logger = logging.getLogger(__name__)

def test_example(page):
    logger.info("This is a test log message")
    # Your test code...
    page.goto("https://practicesoftwaretesting.com")
    expect(page).to_have_title('Practice Software Testing - Toolshop - v5.0')