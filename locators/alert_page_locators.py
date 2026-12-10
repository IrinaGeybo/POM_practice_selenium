from selenium.webdriver.common.by import By

class AlertPageLocators:
    ALERT_LOCATOR=(By.XPATH, "//button[text()='Click for JS Alert']")
    ALERT_CONFIRM_LOCATOR = (By.XPATH, "//button[text()='Click for JS Confirm']")
    ALERT_PROMPT_LOCATOR = (By.XPATH, "//button[text()='Click for JS Prompt']")
    TEXT_RESULT_LOCATOR = (By.XPATH, "//p[@id='result']")