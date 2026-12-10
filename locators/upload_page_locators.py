from selenium.webdriver.common.by import By

class UpLoadPageLocators:
    CHOOSE_THE_FILE_LOCATOR = (By.XPATH, "//input[@id='file-upload']")
    UPLOAD_BUTTON_LOCATOR = (By.XPATH, "//input[@id='file-submit']")
    HEADER_TEXT_LOCATOR = ("xpath", "//div[@class='example']/h3")
    UPLOAD_FILE_NAME_LOCATOR = ("xpath", "//div[@id='uploaded-files']")