# 🎯 PLAYWRIGHT PAGE OBJECT METHODS - CHEAT SHEET

**Quick Reference Guide for BasePage and HomePage**

Legend:

* 🔥 **CRITICAL** - Use daily, memorize these
* ⭐ **IMPORTANT** - Use weekly, know they exist
* 📘 **USEFUL** - Use monthly, discover when needed
* 🔧 **ADVANCED** - Use rarely, for special cases

---

## 🔥 CRITICAL METHODS (Use Daily)

### From BasePage

**Assertions (Replace `expect(page)` with these)**

```python
home_page_obj.assert_url_contains(text)           # Check URL has text
home_page_obj.assert_element_visible(locator)     # Check element visible
```

**Debugging**

```python
home_page_obj.pause()                             # Open Playwright Inspector
home_page_obj.take_screenshot(name)               # Save screenshot
```

**Navigation**

```python
home_page_obj.go_back()                           # Browser back button
home_page_obj.get_current_url()                   # Get current URL
```

---

### From HomePage

**Search**

```python
home_page_obj.search_for_product(product_name)    # Fill + click search
home_page_obj.reset_search()                      # Clear search
```

**Filters**

```python
home_page_obj.filter_by_category(category_name)   # Check category filter
home_page_obj.unfilter_by_category(category_name) # Uncheck category filter
home_page_obj.is_category_filtered(category_name) # Check if filtered
```

**Getters**

```python
home_page_obj.get_product_count()                 # Number of products
home_page_obj.get_all_product_prices()            # List of prices (floats)
```

**Direct Locator Access (No method needed)**

```python
home_page_obj.signin_link.click()                 # Click sign in
home_page_obj.first_product.click()               # Click first product
home_page_obj.cart_icon.click()                   # Click cart
```

---

## ⭐ IMPORTANT METHODS (Use Weekly)

### From BasePage

**Assertions**

```python
assert_url_is(url)                                # Exact URL match
assert_url_matches(pattern)                       # Regex URL match
assert_title_is(title)                            # Exact title match
assert_title_contains(text)                       # Title contains text
assert_element_hidden(locator)                    # Check element hidden
assert_text_visible(text)                         # Text visible on page
```

**Waiting**

```python
wait_for_element(locator, timeout)                # Wait for visible
wait_for_element_hidden(locator, timeout)         # Wait for hidden
wait_for_page_load()                              # Wait for DOM + network
wait_for_url_contains(text, timeout)              # Wait for URL text
```

**Navigation**

```python
navigate_to(url)                                  # Go to URL + wait
refresh()                                         # Reload page
get_title()                                       # Get page title
```

**Element Helpers**

```python
is_visible(locator)                               # Check if visible
is_enabled(locator)                               # Check if enabled
get_text(locator)                                 # Get element text
get_element_count(locator)                        # Count elements
```

---

### From HomePage

**Sorting**

```python
sort_by_label(label)                              # Sort by label text
sort_by_option(option_value)                      # Sort by value
```

**Pagination**

```python
go_to_page(page_number)                           # Go to page N
go_to_next_page()                                 # Next page
go_to_previous_page()                             # Previous page
```

**Filters**

```python
filter_by_brand_index(brand_index)                # Filter by brand position
filter_by_price_range(min_price, max_price)       # Filter by price
reset_all_filters()                               # Reset all filters
```

**Getters**

```python
get_all_product_names()                           # List of product names
get_cart_count()                                  # Items in cart badge
```

**Verification**

```python
is_products_sorted_by_price_ascending()           # Check price sort (low-high)
is_products_sorted_by_price_descending()          # Check price sort (high-low)
is_products_sorted_by_name_ascending()            # Check name sort (A-Z)
```

---

## 📘 USEFUL METHODS (Discover When Needed)

### From BasePage

**Scrolling**

```python
scroll_to_element(locator)                        # Scroll to element
scroll_to_top()                                   # Scroll to top
scroll_to_bottom()                                # Scroll to bottom
```

**Screenshots**

```python
take_full_screenshot(name)                        # Full page screenshot
```

**Element Info**

```python
get_attribute(locator, attribute)                 # Get attribute value
```

**Hard Wait (Use Sparingly!)**

```python
wait(milliseconds)                                # Hard wait
```

---

### From HomePage

**Search**

```python
search_and_wait(product_name)                     # Search + wait for load
```

---

## 🔧 ADVANCED METHODS (Use Rarely)

### From BasePage

**JavaScript Execution**

```python
execute_javascript(script)                        # Run JS in browser
```

**LocalStorage**

```python
get_local_storage_item(key)                       # Get from localStorage
set_local_storage_item(key, value)                # Set in localStorage
clear_local_storage()                             # Clear localStorage
```

**Cookies**

```python
get_cookies()                                     # Get all cookies
clear_cookies()                                   # Clear all cookies
```

---

## 📋 LOCATORS REFERENCE (Direct Access - No Methods)

### Navigation (Use: `locator.click()`)

```python
home_page_obj.signin_link                         # Sign in link
home_page_obj.register_link                       # Register link
home_page_obj.cart_icon                           # Cart icon
home_page_obj.logo                                # Site logo
home_page_obj.user_menu                           # User menu
```

### Search (Use: `locator.fill()` or `.click()`)

```python
home_page_obj.search_input                        # Search input field
home_page_obj.search_submit_button                # Search button
home_page_obj.search_reset_button                 # Reset button
```

### Products (Use: `locator.click()`, `.count()`, `.all_inner_texts()`)

```python
home_page_obj.products                            # All product cards
home_page_obj.first_product                       # First product
home_page_obj.product_names                       # Product name elements
home_page_obj.product_prices                      # Product price elements
home_page_obj.no_results_message                  # No results message
```

### Filters (Use with methods or `.check()`, `.uncheck()`)

```python
home_page_obj.category_checkboxes                 # All category checkboxes
home_page_obj.brand_checkboxes                    # All brand checkboxes
home_page_obj.price_min_input                     # Min price input
home_page_obj.price_max_input                     # Max price input
```

### Sorting & Pagination (Use: `.select_option()`, `.click()`)

```python
home_page_obj.sort_dropdown                       # Sort dropdown
home_page_obj.next_page_button                    # Next page button
home_page_obj.prev_page_button                    # Previous page button
home_page_obj.pagination                          # Pagination container
```

### Footer (Use: `locator.click()`)

```python
home_page_obj.footer                              # Footer element
home_page_obj.footer_privacy_link                 # Privacy link
home_page_obj.footer_terms_link                   # Terms link
home_page_obj.footer_contact_link                 # Contact link
```

### Page Structure (Use: `.is_visible()`)

```python
home_page_obj.navbar                              # Navigation bar
home_page_obj.hero_section                        # Hero section
```

---

## 🎯 USAGE PATTERNS

### Pattern 1: Simple Click (Use Locator Directly)

```python
home_page_obj.signin_link.click()                 # ✅ No method needed
home_page_obj.first_product.click()               # ✅ No method needed
home_page_obj.cart_icon.click()                   # ✅ No method needed
```

### Pattern 2: Multi-Step Action (Use Method)

```python
home_page_obj.search_for_product("hammer")        # ✅ Fill + click
home_page_obj.filter_by_price_range(10, 50)      # ✅ Fill min, max, click
```

### Pattern 3: Assertion (Use BasePage Helper)

```python
home_page_obj.assert_url_contains("/login")       # ✅ Instead of expect()
home_page_obj.assert_element_visible(locator)     # ✅ Instead of expect()
```

### Pattern 4: Get Processed Data (Use Getter)

```python
count = home_page_obj.get_product_count()         # ✅ Returns int
prices = home_page_obj.get_all_product_prices()   # ✅ Returns list[float]
```

---

## 📊 METHOD FREQUENCY (How Often You'll Use Them)

### Daily (Memorize These)

```
search_for_product()
filter_by_category()
assert_url_contains()
get_product_count()
pause()
take_screenshot()

Direct clicks:
.signin_link.click()
.first_product.click()
.cart_icon.click()
```

### Weekly (Know They Exist)

```
sort_by_label()
go_to_page()
wait_for_element()
assert_element_visible()
is_visible()
get_text()
scroll_to_bottom()
```

### Monthly (Discover When Needed)

```
filter_by_price_range()
get_all_product_names()
is_products_sorted_by_price_ascending()
get_attribute()
wait_for_url_contains()
```

### Rarely (Special Cases)

```
execute_javascript()
get_local_storage_item()
clear_cookies()
```

---

## 💡 QUICK DECISION TREE

**"Should I create a method or use locator directly?"**

```
Is it a single action? (click, fill, check)
  → Use locator directly: home_page_obj.signin_link.click()

Does it involve 2+ steps?
  → Create method: search_for_product() (fill + click)

Does it process data?
  → Create method: get_all_product_prices() (extract + convert)

Does it represent business logic?
  → Create method: is_products_sorted_by_price_ascending()

Does it have dynamic parameters?
  → Create method: filter_by_category(category_name)
```

---

## 🎓 MEMORIZATION STRATEGY

### Week 1: Learn These 10

```
1. search_for_product()
2. filter_by_category()
3. assert_url_contains()
4. get_product_count()
5. pause()
6. signin_link.click()
7. first_product.click()
8. wait_for_element()
9. is_visible()
10. take_screenshot()
```

### Week 2: Add These 10

```
11. sort_by_label()
12. go_to_page()
13. assert_element_visible()
14. get_text()
15. scroll_to_bottom()
16. go_back()
17. refresh()
18. get_all_product_prices()
19. filter_by_price_range()
20. reset_search()
```

### After 2 Weeks: You Know 20 Methods!

The other 20+ methods? You'll discover them naturally when you need them. **IDE autocomplete will show them all.**

---

## 🚀 PRO TIPS

1. **Type `.` and wait** - IDE shows all available methods
2. **Hover over method** - See docstring with explanation
3. **Use Ctrl+Click** - Jump to method definition
4. **Start typing method name** - Autocomplete suggests matches
5. **Don't memorize everything** - Learn the 20% you use 80% of the time

---

## 📝 PRINT THIS PAGE

Save this as a PDF or keep it open in a second monitor.
Refer to it when writing tests until methods become natural.

**After 2-3 weeks, you won't need this anymore!** 🎉
