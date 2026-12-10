from locators.download_page_locators import DownLoadPageLocators
from pages.download_page import DownLoadPage
from data.urls import Urls
import os


class TestDownload:
    url = Urls()
    locators = DownLoadPageLocators()

    def test_download(self, driver):
        page=DownLoadPage(driver, f"{self.url.DOWNLOAD_URL}")
        page.open()
        page.download_file(self.locators.DOWNLOAD_LOCATOR_JPG)
        # assert os.path.isdir("data\download"), "Файл не найден на диске"
        list_of_files = os.listdir("data\download")
        print(list_of_files)