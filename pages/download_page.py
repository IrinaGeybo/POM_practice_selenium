from locators.download_page_locators import DownLoadPageLocators
from pages.base_page import BasePage


class DownLoadPage(BasePage):
    locators = DownLoadPageLocators()

    def download_file(self, locator):
        self.element_is_visible(locator).click()