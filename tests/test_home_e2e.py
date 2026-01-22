'''
5️⃣ One (and only one) E2E-lite flow

End-to-end tests are expensive and fragile.

So you create:

ONE happy-path flow from home page

Example:

Home → search → open product → add to cart → cart page

This test proves:

“The site is alive.”

That’s it. No more E2E for the home page.
'''

'''
5️⃣ E2E-lite flow — “Can a user actually buy?”

📁 tests/home/test_home_e2e.py

Only one test here.

Test list:
16. test_home_to_cart_happy_path

Open home page

Click a product

Add product to cart

Go to cart

Assert product is in cart

That’s it.
No checkout. No login. No heroics.
'''

from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_home_to_cart_happy_path(home_page_obj: HomePage):
    '''
    Open home page
    Click a product
    Add product to cart
    Go to cart
    Assert product is in cart
    '''
    
    home_page_obj.first_product.click()
    home_page_obj.add_to_cart_button.click()
    
    home_page_obj.cart_icon.click()
    
    # Assert that a row with a product exists
    expect(home_page_obj.product_in_cart).to_be_visible()
    
    
    

def test_complete_shopping_flow(home_page_obj: HomePage):
    """
    Example test using all component methods.
    
    Notice how readable and maintainable this is!
    """
    
    home_page_obj.search_for_product("hammer")
    expect(home_page_obj.search_term).to_be_visible()
    #home_page_obj.pause()
    search_term = home_page_obj.search_term
    expect(search_term).to_have_text("hammer", ignore_case=True)
    
    home_page_obj.filter_by_category("Hand Tools")
    home_page_obj.set_price_range(min_price=10, max_price=50)
    
    home_page_obj.sort_by_label("Price (High - Low)")
    expect(home_page_obj.product_cards).not_to_have_count(0)
    
    home_page_obj.click_first_product()
    home_page_obj.add_to_cart_button.click()
    assert home_page_obj.get_cart_count() == 1