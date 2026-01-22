'''
3️⃣ Search behavior (not the input itself)

Don’t test:

“Search field accepts text” → useless

Test:

Searching returns results

Searching nonsense returns “no results”

Searching something common shows multiple products

This is functional behavior, not UI vanity.
'''

'''
3️⃣ Search tests — “Can users find things?”

📁 tests/home/test_home_search.py

This tests behavior, not typing.

Test list:
9. test_search_returns_results_for_valid_term

Search for "hammer"

Assert at least 1 product is shown

test_search_no_results_for_gibberish

Search for "asdasdasd123"

Assert “no results” message OR zero products

test_search_clearing_input_restores_products

Search something

Clear input

Assert products reappear

This gives you confidence search isn’t lying.
'''

from playwright.sync_api import Page, expect
from pages.home_page import HomePage
import logging 

logger = logging.getLogger(__name__)

def test_search_returns_results_for_valid_term(home_page_obj: HomePage):
    '''
    Search for "hammer"
    Assert at least 1 product is shown
    '''
    
    print("Actual object type:", type(home_page_obj)) 
    print("HomePage class file:", home_page_obj.__class__.__module__) 
    print("Methods in object:", dir(home_page_obj))

    logger.info(f"Actual object type: {type(home_page_obj)}")
    logger.info(f"HomePage class file: {home_page_obj.__class__.__module__}") 
    logger.info(f"Methods in object: {dir(home_page_obj)}")
    
    home_page_obj.search_for_product("hammer")
    
    # Locate product cards
    # Find all <a> elements with class "card" whose href starts with /product/
    #product_cards = page.locator("a.card[href^='/product/']")

    # Assert that there is at least one product
    expect(home_page_obj.product_cards).not_to_have_count(0)

    

def test_search_no_results_for_gibberish(home_page_obj: HomePage):
    '''
    Search for "asdasdasd123"
    Assert “no results” message OR zero products
    '''
    home_page_obj.search_for_product("asdasdasd123")
    
    # Assert “no results” message
    expect(home_page_obj.no_results_message).to_be_visible()
    
    # Zero products
    expect(home_page_obj.product_cards).to_have_count(0)
    
    
def test_search_clearing_input_restores_products(home_page_obj: HomePage):
    '''
    Search something
    Clear input
    Assert products reappear
    '''
    logger.info("The test <test_search_clearing_input_restores_products> is started")
    
    #initial_count = home_page_obj.product_cards.count()
    initial_count = home_page_obj.get_collection_count_safe(locator=home_page_obj.product_cards, minimum=1)
    logger.info(f"initial_count = {initial_count}")
    
    # Search after 'hammer'
    home_page_obj.search_for_product(product_name="hammer")
    
    # Verify filtered results
    expect(home_page_obj.product_cards.first).to_be_visible()
    
    #filtered_count = home_page_obj.product_cards.count()
    filtered_count = home_page_obj.get_collection_count_safe(locator=home_page_obj.product_cards, minimum=1)
    #print(f'There are {filtered_count} products found after search')
    #logger.info(f"There are {filtered_count} products found after search")
    
    # Click on Search-reset button
    home_page_obj.search_reset_button.click()
    
    # Reset is expected to restore the original count
    expect(home_page_obj.product_cards).to_have_count(initial_count)
    #print(f'There are {home_page_obj.product_cards.count()} products found after reset search')
    logger.info(f"There are {home_page_obj.product_cards.count()} products found after reset search")
    
    
    
    
    
