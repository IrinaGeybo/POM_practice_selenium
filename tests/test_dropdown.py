import pytest
from data.urls import Urls
from data.dropdown import DropDown


class TestDropdown:
    url = Urls()
    dropdown = DropDown()

    def test_default_option_text(self, driver, dropdown_page):
        default_option_text = dropdown_page.get_selected_option_text()
        assert default_option_text == self.dropdown.DEFAULT_OPTION_TEXT, f"Expected default text '{self.dropdown.DEFAULT_OPTION_TEXT}, but got '{default_option_text}'"

    @pytest.mark.parametrize("selected_option", ["Option 1", "Option 2"])
    def test_dropdown(self, driver, selected_option, dropdown_page):
        dropdown_page.select_options_by_visible_text(selected_option)
        selected_options = dropdown_page.get_selected_option_text()
        assert selected_options == selected_option

    def test_dropdown_options_list(self, driver, dropdown_page):
        all_options = dropdown_page.get_dropdown_options()
        assert all_options == self.dropdown.LIST_OF_ALL_OPTIONS

    def test_dropdown_green_outline(self, driver, dropdown_page):
        dropdown_page.select_options_by_visible_text("Option 1")
        outline_color = dropdown_page.get_dropdown_outline_color()
        assert outline_color == "rgba(171, 224, 130, 1)"