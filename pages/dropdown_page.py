from pages.base_page import BasePage
from locators.dropdown_page_locators import DropdownPageLocators
from selenium.webdriver.support.ui import Select



class DropDownPage(BasePage):
    locators = DropdownPageLocators()

    def select_dropdown(self):
        dropdown = self.element_is_visible(self.locators.DROPDOWN_LOCATOR)
        return Select(dropdown)

    def select_options_by_visible_text(self, text):
        self.select_dropdown().select_by_visible_text(text)

    def select_dropdown_option_by_value(self, value):
        self.select_dropdown().select_by_value(value)

    def select_dropdown_option_by_index(self, index):
        self.select_dropdown().select_by_index(index)

    def get_dropdown_options(self):
        all_options_text  = [option.text for option in self.select_dropdown().options]
        return all_options_text

    def get_selected_option_text(self):
        selected_options_text = self.select_dropdown().first_selected_option.text
        return selected_options_text

    def get_dropdown_outline_color(self):
        element = self.driver.find_element(*self.locators.DROPDOWN_LOCATOR)
        return element.value_of_css_property("outline-color")
