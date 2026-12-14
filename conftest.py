import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from functions import get_root_path, clear_download_folder
from pages.alert_page import AlertPage
from data.urls import Urls
from data.data import FilePaths
from pages.dropdown_page import DropDownPage


path = FilePaths()
download_path = get_root_path(path.DOWNLOAD_FOLDER_LOCATION)

url = Urls()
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

    clear_download_folder(download_path)

@pytest.fixture
def alert_page(driver):
    page = AlertPage(driver, url.ALERT_URL)
    page.open()
    return page

@pytest.fixture
def dropdown_page(driver):
    page = DropDownPage(driver, url.DROPDOWN_URL)
    page.open()
    return page

