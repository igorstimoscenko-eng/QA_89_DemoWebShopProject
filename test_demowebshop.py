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


# ===== by TAG_NAME =====

def test_links_by_tag_name(driver_browser):
    a_list = driver_browser.find_elements(By.TAG_NAME, "a")
    assert len(a_list) > 0


def test_images_by_tag_name(driver_browser):
    img_list = driver_browser.find_elements(By.TAG_NAME, "img")
    assert len(img_list) > 0


def test_inputs_by_tag_name(driver_browser):
    input_list = driver_browser.find_elements(By.TAG_NAME, "input")
    assert len(input_list) > 0


def test_form_by_tag_name(driver_browser):
    form = driver_browser.find_element(By.TAG_NAME, "form")
    assert form.get_attribute("action").endswith("/search")


def test_h2_by_tag_name(driver_browser):
    h2 = driver_browser.find_element(By.TAG_NAME, "h2")
    assert h2.text == "Welcome to our store"


def test_h3_by_tag_name(driver_browser):
    h3_list = driver_browser.find_elements(By.TAG_NAME, "h3")
    assert len(h3_list) == 4


def test_ul_by_tag_name(driver_browser):
    ul_list = driver_browser.find_elements(By.TAG_NAME, "ul")
    assert len(ul_list) > 0


def test_li_by_tag_name(driver_browser):
    li_list = driver_browser.find_elements(By.TAG_NAME, "li")
    assert len(li_list) > 0


def test_strong_by_tag_name(driver_browser):
    titles = [s.text.upper() for s in driver_browser.find_elements(By.TAG_NAME, "strong")]
    assert "NEWSLETTER" in titles


def test_labels_by_tag_name(driver_browser):
    labels = [l.text for l in driver_browser.find_elements(By.TAG_NAME, "label")]
    assert labels == ["Excellent", "Good", "Poor", "Very bad"]


# ===== by CSS_SELECTOR =====

def test_logo_is_displayed(driver_browser):
    logo = driver_browser.find_element(By.CSS_SELECTOR, ".header-logo img")
    assert logo.is_displayed()


def test_search_input_is_displayed(driver_browser):
    search_input = driver_browser.find_element(By.CSS_SELECTOR, "#small-searchterms")
    assert search_input.is_displayed()


def test_search_button_is_enabled(driver_browser):
    search_button = driver_browser.find_element(By.CSS_SELECTOR, "input[type='submit']")
    assert search_button.is_enabled()


def test_register_link_is_displayed(driver_browser):
    register_link = driver_browser.find_element(By.CSS_SELECTOR, "a[href='/register']")
    assert register_link.is_displayed()


def test_login_link_is_displayed(driver_browser):
    login_link = driver_browser.find_element(By.CSS_SELECTOR, "[href='/login']")
    assert login_link.text == "Log in"


def test_newsletter_email_is_displayed(driver_browser):
    email = driver_browser.find_element(By.CSS_SELECTOR, "#newsletter-email")
    assert email.is_displayed()


def test_subscribe_button_is_enabled(driver_browser):
    button = driver_browser.find_element(By.CSS_SELECTOR, "[value='Subscribe']")
    assert button.is_enabled()


def test_top_menu_items(driver_browser):
    menu_items = driver_browser.find_elements(By.CSS_SELECTOR, "ul.top-menu > li")
    assert len(menu_items) == 7


def test_product_titles(driver_browser):
    titles = driver_browser.find_elements(By.CSS_SELECTOR, "[class*='product-title']")
    assert len(titles) > 0


def test_search(driver_browser):
    driver_browser.find_element(By.CSS_SELECTOR, "#small-searchterms").clear()
    driver_browser.find_element(By.CSS_SELECTOR, "#small-searchterms").send_keys("computer")
    driver_browser.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
    assert "search?q=computer" in driver_browser.current_url
