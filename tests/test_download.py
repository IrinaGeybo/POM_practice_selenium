from locators.download_page_locators import DownLoadPageLocators
from pages.download_page import DownLoadPage
from data.urls import Urls
import os
from selenium.webdriver.support.ui import WebDriverWait as wait
from data.data import FilePaths
from selenium.common.exceptions import TimeoutException

class TestDownload:
    url = Urls()
    locators = DownLoadPageLocators()
    path = FilePaths()

    def test_download(self, driver):
        page=DownLoadPage(driver, f"{self.url.DOWNLOAD_URL}")
        page.open()
        file_name  = page.download_file(self.locators.DOWNLOAD_LOCATOR_JPG)
        file_path = os.path.join(self.path.DOWNLOAD_FOLDER_LOCATION, file_name)
        try:
            wait(driver, 10).until(lambda d: os.path.exists(file_path))
        except TimeoutException:
            pass
        assert os.path.exists(file_path), f"Файл {file_name} не скачался"