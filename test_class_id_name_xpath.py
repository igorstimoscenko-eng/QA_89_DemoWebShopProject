from selenium.webdriver.common.by import By


# Fixture driver_browser is in conftest.py


# ===== By.CLASS_NAME (class that exists only once on the page) =====

def test_logo_by_class(driver_browser):
    logo = driver_browser.find_element(By.CLASS_NAME, "header-logo")
    assert logo.is_displayed()


def test_register_by_class(driver_browser):
    register = driver_browser.find_element(By.CLASS_NAME, "ico-register")
    assert register.text == "Register"


def test_top_menu_by_class(driver_browser):
    top_menu = driver_browser.find_element(By.CLASS_NAME, "top-menu")
    assert top_menu.is_displayed()


# ===== By.ID (always unique) =====

def test_cart_by_id(driver_browser):
    cart = driver_browser.find_element(By.ID, "topcartlink")
    assert "Shopping cart" in cart.text


def test_subscribe_by_id(driver_browser):
    subscribe = driver_browser.find_element(By.ID, "newsletter-subscribe-button")
    assert subscribe.is_enabled()


# ===== attribute [] (tag + attribute, so the match is unique) =====

def test_login_by_attribute(driver_browser):
    login = driver_browser.find_element(By.CSS_SELECTOR, "a.ico-login[href='/login']")
    assert login.text == "Log in"


def test_search_button_by_attribute(driver_browser):
    search_button = driver_browser.find_element(
        By.CSS_SELECTOR, "input.search-box-button[value='Search']"
    )
    assert search_button.is_enabled()


# ===== By.NAME =====

def test_search_input_by_name(driver_browser):
    search_input = driver_browser.find_element(By.NAME, "q")
    assert search_input.get_attribute("id") == "small-searchterms"


def test_newsletter_email_by_name(driver_browser):
    email = driver_browser.find_element(By.NAME, "NewsletterEmail")
    assert email.get_attribute("id") == "newsletter-email"


def test_poll_answers_by_name(driver_browser):
    poll_answers = driver_browser.find_elements(By.NAME, "pollanswers-1")
    assert len(poll_answers) == 4


# ===== By.XPATH (anchored to id / unique class, not to "any element") =====

def test_login_by_xpath_text(driver_browser):
    login = driver_browser.find_element(
        By.XPATH, "//div[@class='header-links']//a[text()='Log in']"
    )
    assert login.get_attribute("href").endswith("/login")


def test_vote_by_xpath(driver_browser):
    vote = driver_browser.find_element(By.XPATH, "//input[@id='vote-poll-1' and @value='Vote']")
    assert vote.is_enabled()


def test_form_by_xpath_parent(driver_browser):
    form = driver_browser.find_element(By.XPATH, "//input[@id='small-searchterms']/parent::form")
    assert form.get_attribute("action").endswith("/search")


def test_newsletter_block_by_xpath_ancestor(driver_browser):
    block = driver_browser.find_element(
        By.XPATH, "//input[@id='newsletter-email']/ancestor::div[contains(@class,'block-newsletter')]"
    )
    assert block.is_displayed()


def test_add_to_cart_by_xpath_descendant(driver_browser):
    buttons = driver_browser.find_elements(
        By.XPATH,
        "//div[contains(@class,'product-grid')]//input[contains(@class,'product-box-add-to-cart-button')]"
    )
    assert len(buttons) > 0


def test_poll_vote(driver_browser):
    driver_browser.find_element(
        By.XPATH, "//div[@id='poll-block-1']//label[text()='Good']/preceding-sibling::input"
    ).click()
    assert driver_browser.find_element(By.ID, "pollanswers-2").is_selected()
