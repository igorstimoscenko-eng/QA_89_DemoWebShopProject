from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # open site
    driver.get("https://demowebshop.tricentis.com/")

    # ===== by tag name: 10 tags (TAG_NAME + the same via CSS_SELECTOR) =====

    # 1. a - links
    a_list = driver.find_elements(By.TAG_NAME, "a")
    a_list_1 = driver.find_elements(By.CSS_SELECTOR, "a")
    print("a:", len(a_list))

    # 2. img - images
    img_list = driver.find_elements(By.TAG_NAME, "img")
    img_list_1 = driver.find_elements(By.CSS_SELECTOR, "img")
    print("img:", len(img_list))

    # 3. input - search, newsletter, poll, add-to-cart
    input_box = driver.find_element(By.TAG_NAME, "input")
    input_box_1 = driver.find_element(By.CSS_SELECTOR, "input")
    input_list = driver.find_elements(By.TAG_NAME, "input")
    print("input:", len(input_list))

    # 4. form - search form
    form = driver.find_element(By.TAG_NAME, "form")
    form_1 = driver.find_element(By.CSS_SELECTOR, "form")
    print("form action:", form.get_attribute("action"))

    # 5. h2 - "Welcome to our store" + product titles
    h2 = driver.find_element(By.TAG_NAME, "h2")
    h2_1 = driver.find_element(By.CSS_SELECTOR, "h2")
    print("h2:", h2.text)

    # 6. h3 - footer column titles
    h3_list = driver.find_elements(By.TAG_NAME, "h3")
    h3_list_1 = driver.find_elements(By.CSS_SELECTOR, "h3")
    for h3 in h3_list:
        print("h3:", h3.text)

    # 7. ul - lists (menus, footer)
    ul_list = driver.find_elements(By.TAG_NAME, "ul")
    ul_list_1 = driver.find_elements(By.CSS_SELECTOR, "ul")
    print("ul:", len(ul_list))

    # 8. li - list items
    li_list = driver.find_elements(By.TAG_NAME, "li")
    li_list_1 = driver.find_elements(By.CSS_SELECTOR, "li")
    print("li:", len(li_list))

    # 9. strong - block titles (Categories, Newsletter, ...)
    strong_list = driver.find_elements(By.TAG_NAME, "strong")
    strong_list_1 = driver.find_elements(By.CSS_SELECTOR, "strong")
    for strong in strong_list:
        print("strong:", strong.text)

    # 10. label - poll answers
    label_list = driver.find_elements(By.TAG_NAME, "label")
    label_list_1 = driver.find_elements(By.CSS_SELECTOR, "label")
    for label in label_list:
        print("label:", label.text)

    # ===== CSS selectors =====

    # by class -> .
    logo = driver.find_element(By.CLASS_NAME, "header-logo")
    logo_1 = driver.find_element(By.CSS_SELECTOR, ".header-logo")
    search_box = driver.find_element(By.CSS_SELECTOR, ".search-box")

    # by id -> #
    search_input = driver.find_element(By.ID, "small-searchterms")
    search_input_1 = driver.find_element(By.CSS_SELECTOR, "#small-searchterms")
    newsletter_email = driver.find_element(By.CSS_SELECTOR, "#newsletter-email")

    # by attribute -> [attr='value']
    search_input_2 = driver.find_element(By.CSS_SELECTOR, "[name='q']")
    login_link = driver.find_element(By.CSS_SELECTOR, "[href='/login']")
    subscribe_button = driver.find_element(By.CSS_SELECTOR, "[value='Subscribe']")

    # tag + attribute
    search_button = driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
    register_link = driver.find_element(By.CSS_SELECTOR, "a[href='/register']")

    # start -> ^   end -> $   contains -> *
    starts = driver.find_element(By.CSS_SELECTOR, "[class^='header']")
    ends = driver.find_element(By.CSS_SELECTOR, "[class$='button']")
    contains = driver.find_elements(By.CSS_SELECTOR, "[class*='product-title']")
    print("product titles:", len(contains))

    # child -> >   descendant -> space
    menu_items = driver.find_elements(By.CSS_SELECTOR, "ul.top-menu > li")
    product_items = driver.find_elements(By.CSS_SELECTOR, "div.product-grid > div.item-box")
    header_links = driver.find_elements(By.CSS_SELECTOR, ".header-links a")
    print("top menu:", len(menu_items), "products:", len(product_items))

finally:
    driver.quit()
