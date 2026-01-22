"""
============================================================================
LOCAL CONFTEST.PY - Page Object Fixtures
============================================================================
Location: tests/conftest.py

This file contains PAGE FIXTURES specific to your application.
Works together with the GLOBAL conftest.py (project root).

Purpose:
- Page object fixtures (HomePage, LoginPage, etc.)
- Test data fixtures
- Common test utilities

Global conftest.py handles:
- Results folders
- Screenshots
- Logging
- Test banners

============================================================================
"""

import pytest
from playwright.sync_api import Page
from pages.home_page import HomePage
from config.config import Config

# Optional: Import other page objects as you create them
# from pages.login_page import LoginPage
# from pages.product_detail_page import ProductDetailPage
# from pages.cart_page import CartPage


# ============================================================================
# PAGE OBJECT FIXTURES
# ============================================================================

@pytest.fixture
def home_page_obj(page: Page) -> HomePage:
    """
    Provides HomePage instance with navigation.
    
    Navigates to home page before each test.
    Returns HomePage object ready to use.
    
    Usage in tests:
        def test_search(home_page_obj: HomePage):
            home_page_obj.search_for_product("hammer")
            assert home_page_obj.get_product_count() > 0
    
    Args:
        page: Playwright Page instance (from pytest-playwright)
        
    Returns:
        HomePage: HomePage object instance
    """
    #page.goto("https://practicesoftwaretesting.com")
    page.goto(Config.BASE_URL)
    
    return HomePage(page)


# Uncomment and customize as you create more page objects:

# @pytest.fixture
# def login_page_obj(page: Page) -> LoginPage:
#     """
#     Provides LoginPage instance with navigation.
#     
#     Usage:
#         def test_login(login_page_obj: LoginPage):
#             login_page_obj.login("user@example.com", "password")
#             login_page_obj.assert_url_contains("/dashboard")
#     """
#     page.goto("https://practicesoftwaretesting.com/auth/login")
#     return LoginPage(page)


# @pytest.fixture
# def product_detail_page_obj(page: Page) -> ProductDetailPage:
#     """
#     Provides ProductDetailPage instance.
#     
#     Note: Doesn't navigate - expects test to navigate first.
#     
#     Usage:
#         def test_add_to_cart(home_page_obj: HomePage, product_detail_page_obj: ProductDetailPage):
#             home_page_obj.first_product.click()
#             product_detail_page_obj.add_to_cart_button.click()
#     """
#     return ProductDetailPage(page)


# @pytest.fixture
# def cart_page_obj(page: Page) -> CartPage:
#     """
#     Provides CartPage instance with navigation.
#     
#     Usage:
#         def test_remove_item(cart_page_obj: CartPage):
#             cart_page_obj.remove_first_item()
#             assert cart_page_obj.get_item_count() == 0
#     """
#     page.goto("https://practicesoftwaretesting.com/cart")
#     return CartPage(page)


# ============================================================================
# AUTHENTICATED USER FIXTURES (Uncomment when LoginPage is ready)
# ============================================================================

# @pytest.fixture
# def authenticated_page(page: Page) -> Page:
#     """
#     Provides a page with user already logged in.
#     
#     Logs in once before test, then returns page ready to use.
#     Useful for tests that require authentication.
#     
#     Usage:
#         def test_profile(authenticated_page: Page):
#             # User is already logged in!
#             authenticated_page.goto("https://practicesoftwaretesting.com/profile")
#             expect(authenticated_page.get_by_text("Welcome")).to_be_visible()
#     
#     Args:
#         page: Playwright Page instance
#         
#     Returns:
#         Page: Playwright Page with authenticated session
#     """
#     from pages.login_page import LoginPage
#     
#     # Navigate to login page
#     login_page = LoginPage(page)
#     page.goto("https://practicesoftwaretesting.com/auth/login")
#     
#     # Perform login
#     login_page.login(
#         email="customer@practicesoftwaretesting.com",
#         password="welcome01"
#     )
#     
#     # Wait for login success (adjust selector as needed)
#     page.wait_for_url("**/account")
#     
#     return page


# @pytest.fixture
# def authenticated_home_page(authenticated_page: Page) -> HomePage:
#     """
#     Provides HomePage with user already logged in.
#     
#     Combines authentication + navigation to home page.
#     
#     Usage:
#         def test_search_while_logged_in(authenticated_home_page: HomePage):
#             authenticated_home_page.search_for_product("hammer")
#             assert authenticated_home_page.get_product_count() > 0
#     """
#     authenticated_page.goto("https://practicesoftwaretesting.com")
#     return HomePage(authenticated_page)


# ============================================================================
# TEST DATA FIXTURES
# ============================================================================

# Uncomment when you have test data needs:

# @pytest.fixture
# def valid_user_credentials() -> dict:
#     """
#     Provides valid user credentials for login tests.
#     
#     Usage:
#         def test_login(login_page_obj: LoginPage, valid_user_credentials: dict):
#             login_page_obj.login(
#                 valid_user_credentials["email"],
#                 valid_user_credentials["password"]
#             )
#     
#     Returns:
#         dict: User credentials with email and password
#     """
#     return {
#         "email": "customer@practicesoftwaretesting.com",
#         "password": "welcome01"
#     }


# @pytest.fixture
# def invalid_user_credentials() -> dict:
#     """
#     Provides invalid credentials for negative tests.
#     
#     Usage:
#         def test_login_failure(login_page_obj: LoginPage, invalid_user_credentials: dict):
#             login_page_obj.login(
#                 invalid_user_credentials["email"],
#                 invalid_user_credentials["password"]
#             )
#             login_page_obj.assert_element_visible(login_page_obj.error_message)
#     """
#     return {
#         "email": "invalid@example.com",
#         "password": "wrongpassword"
#     }


# @pytest.fixture
# def test_product_data() -> dict:
#     """
#     Provides test product data.
#     
#     Usage:
#         def test_search(home_page_obj: HomePage, test_product_data: dict):
#             home_page_obj.search_for_product(test_product_data["name"])
#     """
#     return {
#         "name": "Thor Hammer",
#         "category": "Hand Tools",
#         "min_price": 10.00,
#         "max_price": 50.00
#     }


# ============================================================================
# HELPER FIXTURES
# ============================================================================

@pytest.fixture
def wait_for_animation(page: Page):
    """
    Provides a function to wait for CSS animations to complete.
    
    Useful when elements have transitions or animations.
    
    Usage:
        def test_modal(home_page_obj: HomePage, wait_for_animation):
            home_page_obj.some_button.click()
            wait_for_animation(500)  # Wait 500ms for animation
            expect(home_page_obj.modal).to_be_visible()
    
    Args:
        page: Playwright Page instance
        
    Returns:
        function: Function that waits for specified milliseconds
    """
    def wait(milliseconds: int = 300):
        page.wait_for_timeout(milliseconds)
    return wait


# @pytest.fixture
# def clear_cart(page: Page, cart_page_obj: CartPage):
#     """
#     Ensures cart is empty before test.
#     
#     Usage:
#         def test_add_to_cart(home_page_obj: HomePage, clear_cart):
#             # Cart is guaranteed empty
#             home_page_obj.first_product.click()
#             # ... add to cart test
#     """
#     page.goto("https://practicesoftwaretesting.com/cart")
#     
#     # Clear all items
#     while cart_page_obj.get_item_count() > 0:
#         cart_page_obj.remove_first_item()
#     
#     # Navigate back to home
#     page.goto("https://practicesoftwaretesting.com")


# ============================================================================
# PARAMETRIZED TEST DATA
# ============================================================================

# Use these for data-driven tests

@pytest.fixture(params=["hammer", "screwdriver", "pliers"])
def search_term(request):
    """
    Provides multiple search terms for parametrized tests.
    
    Test will run once for each parameter.
    
    Usage:
        def test_search_products(home_page_obj: HomePage, search_term: str):
            # This test runs 3 times (hammer, screwdriver, pliers)
            home_page_obj.search_for_product(search_term)
            assert home_page_obj.get_product_count() > 0
    
    Returns:
        str: Search term
    """
    return request.param


# @pytest.fixture(params=["Hand Tools", "Power Tools", "Other"])
# def category_name(request):
#     """
#     Provides multiple category names for parametrized tests.
#     
#     Usage:
#         def test_filter_by_category(home_page_obj: HomePage, category_name: str):
#             # This test runs 3 times (one per category)
#             home_page_obj.filter_by_category(category_name)
#             assert home_page_obj.is_category_filtered(category_name)
#     """
#     return request.param


# @pytest.fixture(params=[
#     {"min": 10, "max": 50},
#     {"min": 50, "max": 100},
#     {"min": 100, "max": 200}
# ])
# def price_range(request):
#     """
#     Provides multiple price ranges for parametrized tests.
#     
#     Usage:
#         def test_price_filter(home_page_obj: HomePage, price_range: dict):
#             # Test runs 3 times with different price ranges
#             home_page_obj.filter_by_price_range(
#                 price_range["min"],
#                 price_range["max"]
#             )
#     """
#     return request.param


# ============================================================================
# SCOPE EXAMPLES
# ============================================================================
"""
Fixture Scopes Explained:

scope="function" (default)
    - Created/destroyed for EACH test
    - Use for: Page objects, test data
    - Example: home_page_obj fixture above

scope="class"
    - Created once per test class
    - Shared by all tests in the class
    - Use for: Expensive setup shared by related tests

scope="module"
    - Created once per test file
    - Shared by all tests in the file
    - Use for: Database connections, API clients

scope="session"
    - Created once per entire test session
    - Shared by ALL tests
    - Use for: Browser instances (handled by pytest-playwright)

Example:

@pytest.fixture(scope="session")
def api_client():
    # Created once for entire test run
    client = APIClient()
    yield client
    client.close()

@pytest.fixture(scope="function")
def home_page_obj(page: Page):
    # Created fresh for each test
    page.goto("https://...")
    return HomePage(page)
"""


# ============================================================================
# USAGE EXAMPLES
# ============================================================================
"""
How to use these fixtures in your tests:

1. BASIC PAGE OBJECT USAGE:
   
   def test_search(home_page_obj: HomePage):
       home_page_obj.search_for_product("hammer")
       assert home_page_obj.get_product_count() > 0


2. MULTIPLE PAGE OBJECTS:
   
   def test_login_and_search(login_page_obj: LoginPage, home_page_obj: HomePage):
       # Login first
       login_page_obj.login("user@example.com", "password")
       
       # Then search
       home_page_obj.search_for_product("hammer")


3. WITH TEST DATA:
   
   def test_login(login_page_obj: LoginPage, valid_user_credentials: dict):
       login_page_obj.login(
           valid_user_credentials["email"],
           valid_user_credentials["password"]
       )


4. AUTHENTICATED TESTS:
   
   def test_profile(authenticated_home_page: HomePage):
       # User is already logged in!
       authenticated_home_page.cart_icon.click()


5. PARAMETRIZED TESTS:
   
   def test_search_multiple_terms(home_page_obj: HomePage, search_term: str):
       # Runs 3 times with different search terms
       home_page_obj.search_for_product(search_term)
       assert home_page_obj.get_product_count() > 0


6. COMBINING FIXTURES:
   
   def test_complex_scenario(
       home_page_obj: HomePage,
       valid_user_credentials: dict,
       wait_for_animation
   ):
       home_page_obj.signin_link.click()
       wait_for_animation(500)
       # ... rest of test
"""


# ============================================================================
# CUSTOMIZATION GUIDE
# ============================================================================
"""
How to customize this file for YOUR project:

1. UPDATE BASE URL:
   - Change "https://practicesoftwaretesting.com" to your site
   - Do this in home_page_obj fixture and base_url fixture

2. ADD PAGE OBJECT FIXTURES:
   - Copy the home_page_obj pattern
   - Change class name (LoginPage, CartPage, etc.)
   - Update URL if needed

3. ADD TEST DATA:
   - Create fixtures for valid/invalid credentials
   - Add fixtures for test products, users, etc.
   - Keep data centralized for easy updates

4. ADD AUTHENTICATION:
   - Uncomment authenticated_page fixture
   - Update login credentials
   - Adjust selectors for your login flow

5. ADD PARAMETRIZED DATA:
   - Use @pytest.fixture(params=[...])
   - Great for testing multiple inputs
   - Keeps tests DRY

REMEMBER:
- This file is for PAGE-SPECIFIC fixtures
- Global conftest.py handles SESSION-LEVEL stuff
- Keep fixtures simple and focused
- Document with clear docstrings
"""