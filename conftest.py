import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from functions import get_root_path
from pages.alert_page import AlertPage
from data.urls import Urls

download_path = get_root_path("data\download")


@pytest.fixture
def driver():
    prefs = {
        "download.default_directory": download_path
    }
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def alert_page(driver):
    url = Urls()
    page = AlertPage(driver, url.ALERT_URL)
    page.open()
    return page