import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://demowebshop.tricentis.com/"


@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()
    driver.get(URL)

    yield driver

    driver.quit()


# ===== By.CLASS_NAME =====

def test_logo_by_class(driver_browser):
    logo = driver_browser.find_element(By.CLASS_NAME, "header-logo")
    assert logo.is_displayed()


def test_register_by_class(driver_browser):
    register = driver_browser.find_element(By.CLASS_NAME, "ico-register")
    assert register.text == "Register"


def test_top_menu_by_class(driver_browser):
    top_menu = driver_browser.find_element(By.CLASS_NAME, "top-menu")
    assert top_menu.is_displayed()


# ===== By.ID =====

def test_cart_by_id(driver_browser):
    cart = driver_browser.find_element(By.ID, "topcartlink")
    assert "Shopping cart" in cart.text


def test_subscribe_by_id(driver_browser):
    subscribe = driver_browser.find_element(By.ID, "newsletter-subscribe-button")
    assert subscribe.is_enabled()


# ===== attribute [] =====

def test_login_by_attribute(driver_browser):
    login = driver_browser.find_element(By.CSS_SELECTOR, "[href='/login']")
    assert login.text == "Log in"


def test_search_button_by_attribute(driver_browser):
    search_button = driver_browser.find_element(By.CSS_SELECTOR, "[value='Search']")
    assert search_button.is_enabled()


# ===== By.NAME =====

def test_search_input_by_name(driver_browser):
    search_input = driver_browser.find_element(By.NAME, "q")
    assert search_input.is_displayed()


def test_newsletter_email_by_name(driver_browser):
    email = driver_browser.find_element(By.NAME, "NewsletterEmail")
    assert email.is_displayed()


def test_poll_answers_by_name(driver_browser):
    poll_answers = driver_browser.find_elements(By.NAME, "pollanswers-1")
    assert len(poll_answers) == 4


# ===== By.XPATH =====

def test_login_by_xpath_text(driver_browser):
    login = driver_browser.find_element(By.XPATH, "//a[text()='Log in']")
    assert login.is_displayed()


def test_vote_by_xpath(driver_browser):
    vote = driver_browser.find_element(By.XPATH, "//input[@value='Vote']")
    assert vote.is_enabled()


def test_form_by_xpath_parent(driver_browser):
    form = driver_browser.find_element(By.XPATH, "//input[@id='small-searchterms']/..")
    assert form.tag_name == "form"


def test_newsletter_block_by_xpath_ancestor(driver_browser):
    block = driver_browser.find_element(
        By.XPATH, "//strong[text()='Newsletter']/ancestor::div[@class='block block-newsletter']"
    )
    assert block.is_displayed()


def test_add_to_cart_by_xpath_descendant(driver_browser):
    buttons = driver_browser.find_elements(
        By.XPATH, "//div[@class='product-item']//input[@value='Add to cart']"
    )
    assert len(buttons) > 0


def test_poll_vote(driver_browser):
    driver_browser.find_element(By.XPATH, "//label[text()='Good']/preceding-sibling::input").click()
    assert driver_browser.find_element(By.ID, "pollanswers-2").is_selected()
