from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # open site
    driver.get("https://demowebshop.tricentis.com/")

    # ===== 10 elements: By.CLASS_NAME / By.ID / attribute [] / By.NAME + XPATH =====

    # 1. logo - by class
    logo = driver.find_element(By.CLASS_NAME, "header-logo")
    logo_1 = driver.find_element(By.CSS_SELECTOR, ".header-logo")
    logo_2 = driver.find_element(By.XPATH, "//div[@class='header-logo']")

    # 2. Register link - by class + attribute
    register = driver.find_element(By.CLASS_NAME, "ico-register")
    register_1 = driver.find_element(By.CSS_SELECTOR, "[href='/register']")
    register_2 = driver.find_element(By.XPATH, "//a[@class='ico-register']")

    # 3. Log in link - by class + attribute + text (text only XPath)
    login = driver.find_element(By.CLASS_NAME, "ico-login")
    login_1 = driver.find_element(By.CSS_SELECTOR, "[href='/login']")
    login_2 = driver.find_element(By.XPATH, "//a[text()='Log in']")

    # 4. Shopping cart - by id
    cart = driver.find_element(By.ID, "topcartlink")
    cart_1 = driver.find_element(By.CSS_SELECTOR, "#topcartlink")
    cart_2 = driver.find_element(By.XPATH, "//li[@id='topcartlink']")

    # 5. Search input - by id + by name + attribute
    search_input = driver.find_element(By.ID, "small-searchterms")
    search_input_1 = driver.find_element(By.NAME, "q")
    search_input_2 = driver.find_element(By.CSS_SELECTOR, "[name='q']")
    search_input_3 = driver.find_element(By.XPATH, "//input[@id='small-searchterms']")
    search_input_4 = driver.find_element(By.XPATH, "//input[@name='q']")

    # 6. Search button - by class + attribute
    search_button = driver.find_element(By.CLASS_NAME, "search-box-button")
    search_button_1 = driver.find_element(By.CSS_SELECTOR, "[value='Search']")
    search_button_2 = driver.find_element(By.XPATH, "//input[@value='Search']")

    # 7. Top menu - by class
    top_menu = driver.find_element(By.CLASS_NAME, "top-menu")
    top_menu_1 = driver.find_element(By.CSS_SELECTOR, ".top-menu")
    top_menu_2 = driver.find_element(By.XPATH, "//ul[@class='top-menu']")

    # 8. Newsletter email - by id + by name
    email = driver.find_element(By.ID, "newsletter-email")
    email_1 = driver.find_element(By.NAME, "NewsletterEmail")
    email_2 = driver.find_element(By.CSS_SELECTOR, "[name='NewsletterEmail']")
    email_3 = driver.find_element(By.XPATH, "//input[@name='NewsletterEmail']")

    # 9. Subscribe button - by id + attribute
    subscribe = driver.find_element(By.ID, "newsletter-subscribe-button")
    subscribe_1 = driver.find_element(By.CSS_SELECTOR, "[value='Subscribe']")
    subscribe_2 = driver.find_element(By.XPATH, "//input[@id='newsletter-subscribe-button']")

    # 10. Poll answers - by name (list) + by id + attribute
    poll_answers = driver.find_elements(By.NAME, "pollanswers-1")
    poll_answer_1 = driver.find_element(By.ID, "pollanswers-1")
    poll_answers_1 = driver.find_elements(By.CSS_SELECTOR, "[type='radio']")
    poll_answers_2 = driver.find_elements(By.XPATH, "//input[@type='radio']")
    print("poll answers:", len(poll_answers))

    # vote button - by id + by class
    vote = driver.find_element(By.ID, "vote-poll-1")
    vote_1 = driver.find_element(By.CLASS_NAME, "vote-poll-button")
    vote_2 = driver.find_element(By.XPATH, "//input[@value='Vote']")

    # ===== more XPath =====

    # by text
    categories = driver.find_element(By.XPATH, "//strong[text()='Categories']")
    # contains
    computers = driver.find_elements(By.XPATH, "//a[contains(text(),'Computers')]")
    # starts-with
    apparel = driver.find_elements(By.XPATH, "//a[starts-with(@href,'/apparel')]")
    # index
    first_product = driver.find_element(By.XPATH, "(//h2[@class='product-title'])[1]/a")
    print("first product:", first_product.text)

    # parent
    form = driver.find_element(By.XPATH, "//input[@id='small-searchterms']/..")
    form_1 = driver.find_element(By.XPATH, "//input[@id='small-searchterms']/parent::form")
    # ancestor
    newsletter_block = driver.find_element(
        By.XPATH, "//strong[text()='Newsletter']/ancestor::div[@class='block block-newsletter']"
    )
    # siblings
    good_radio = driver.find_element(By.XPATH, "//label[text()='Good']/preceding-sibling::input")
    wishlist = driver.find_element(By.XPATH, "//li[@id='topcartlink']/following-sibling::li/a")
    # descendant
    add_to_cart = driver.find_elements(
        By.XPATH, "//div[@class='product-item']//input[@value='Add to cart']"
    )
    print("add to cart buttons:", len(add_to_cart))

finally:
    driver.quit()
