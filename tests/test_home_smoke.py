'''
1️⃣ Smoke tests (existence & load)

These are boring but critical.

Purpose: “Is the page even usable?”

Examples:

Home page loads (status + title)

Product list is visible

At least one product card is shown

Header and footer are visible

👉 These catch catastrophic failures.

Many small tests, not one big one.
'''

'''
1️⃣ Smoke tests — “Is the page alive?”

📁 tests/home/test_home_smoke.py

These should be fast and boring.

Test list:

test_home_page_loads

Go to /

Assert page title contains “Practice Software Testing”

test_home_products_are_visible

Assert product grid/list is visible

Assert at least 1 product card exists

test_home_header_is_visible

Assert header/navbar is visible

test_home_footer_is_visible

Assert footer is visible

👉 If any of these fail, nothing else matters.
'''

import re
from playwright.sync_api import expect
from pages.home_page import HomePage
import logging 

logger = logging.getLogger(__name__)


def test_home_page_loads(home_page_obj: HomePage):
    '''
    Go to /
    Assert page title contains “Practice Software Testing”
    '''
    # Initial state: Ensure product_cards exist initially 
    expect(home_page_obj.product_cards).not_to_have_count(0)

    expect(home_page_obj.page).to_have_title(re.compile(".*Practice Software Testing"))
    
    
def test_home_products_are_visible(home_page_obj: HomePage):
    '''
    Assert product grid/list is visible
    Assert at least 1 product card exists
    '''
    
    # 1️⃣ Assert product grid/list container is visible
    # Because There is NO stable data-test for the product list container, we must use this:
    expect(home_page_obj.product_cards.first).to_be_visible()

    # 2️⃣ Assert at least one product card exists
    # Because The data-test on products is dynamic (IDs change), we must use this:
    expect(home_page_obj.product_cards).not_to_have_count(0)

    
def test_home_header_is_visible(home_page_obj: HomePage):   
    '''
    Assert header/navbar is visible
    '''
    # Assert the navbar container is visible
    expect(home_page_obj.navbar).to_be_visible()
    
    
def test_home_footer_is_visible(home_page_obj: HomePage):
    '''
    Assert footer is visible
    ''' 
    expect(home_page_obj.footer).to_be_visible()