from locators.download_page_locators import DownLoadPageLocators
from pages.base_page import BasePage


class DownLoadPage(BasePage):
    locators = DownLoadPageLocators()

    def download_file(self, locator):
        element = self.element_is_clickable(locator)
        file_name = element.text
        element.click()
        return file_name
