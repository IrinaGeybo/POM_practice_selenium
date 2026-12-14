from pages.upload_page import UpLoadPage
from data.urls import Urls
import time
import os
from functions import get_root_path
import pytest


class TestUpload:
    url = Urls()


    @pytest.mark.parametrize("file_name", ["star.png"])
    def test_upload(self, driver, file_name):
        page = UpLoadPage(driver, f"{self.url.UPLOAD_URL}")
        page.open()
        page.upload_file(file_name)
        h3_text, file_name_text = page.check_upload_file()
        assert h3_text == "File Uploaded!"
        assert file_name_text == file_name