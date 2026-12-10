from locators.upload_page_locators import UpLoadPageLocators
from pages.base_page import BasePage
from functions import get_root_path
from data.data import FilePaths
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

class UpLoadPage(BasePage):
    locators = UpLoadPageLocators()
    paths = FilePaths()

    def upload_file(self, file_name):
        file_path = get_root_path(os.path.join(self.paths.UPLOAD_FOLDER_LOCATION, file_name))
        self.element_is_visible(self.locators.CHOOSE_THE_FILE_LOCATOR).send_keys(file_path)
        self.element_is_clickable(self.locators.UPLOAD_BUTTON_LOCATOR).click()

    def check_upload_file(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.text_to_be_present_in_element(self.locators.HEADER_TEXT_LOCATOR, "File Uploaded!"))
        h3_text = self.element_is_visible(self.locators.HEADER_TEXT_LOCATOR).text
        file_name_text = self.element_is_visible(self.locators.UPLOAD_FILE_NAME_LOCATOR).text
        return h3_text, file_name_text
