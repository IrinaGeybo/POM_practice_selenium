import pytest
from data.alert_messages import AlertMessage, AlertResultMessage, AlertConstants
from data.urls import Urls

class TestAlert:
    url=Urls()
    alert_message=AlertMessage()
    alert_result_message=AlertResultMessage()
    alert_constants=AlertConstants()


    def test_alert_text(self, driver, alert_page):
        alert_text = alert_page.alert()
        assert alert_text == self.alert_message.ALERT_TEXT

    def test_alert_result_message(self, driver, alert_page):
        alert_page.alert()
        result_text = alert_page.get_text()
        assert result_text == self.alert_result_message.ALERT_RESULT_MESSAGE

    @pytest.mark.parametrize("value", [("YES", "Ok"), ("NO", "Cancel")])
    def test_alert_confirm_result_message(self, driver, alert_page, value):
        alert_page.alert_confirm(value[0])
        text=alert_page.get_text()
        assert text == f"{self.alert_result_message.ALERT_CONFIRM_RESULT_MESSAGE}{value[1]}"


    def test_alert_confirm_text(self, driver, alert_page):
        alert_text = alert_page.alert_confirm("YES")
        assert alert_text == self.alert_message.ALERT_CONFIRM_TEXT


    def test_alert_prompt_text(self,driver, alert_page):
        alert_text  = alert_page.alert_prompt(f"{self.alert_constants.PROMPT_INPUT_TEXT}")
        assert alert_text == self.alert_message.ALERT_PROMPT_TEXT

    def test_alert_prompt_result_message(self, driver, alert_page ):
        alert_page.alert_prompt(f"{self.alert_constants.PROMPT_INPUT_TEXT}")
        text=alert_page.get_text()
        assert text == f"{self.alert_result_message.ALERT_PROMPT_RESULT_MESSAGE}{self.alert_constants.PROMPT_INPUT_TEXT}"



