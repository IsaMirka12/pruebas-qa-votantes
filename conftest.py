import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import yaml

@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def user_data():
    with open("data/config.yaml") as f:
        data = yaml.safe_load(f)
    return {
        "base_url": data["environments"]["prod"]["base_url"],
        "username": data["users"]["admin"]["username"],
        "password": data["users"]["admin"]["password"]
    }

@pytest.fixture(scope="function")
def logged_in_driver(driver, user_data):
    from pages.login_page import LoginPage
    login_page = LoginPage(driver, user_data["base_url"])
    login_page.open()
    login_page.set_username(user_data["username"])
    login_page.set_password(user_data["password"])
    login_page.click_login()
    yield driver
