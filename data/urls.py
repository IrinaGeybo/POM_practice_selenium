from urllib.parse import urljoin


class Urls:
    BASE_URL = "https://the-internet.herokuapp.com"
    DOWNLOAD_URL = urljoin(BASE_URL, "/download")
    UPLOAD_URL = urljoin(BASE_URL, "/upload")
    ALERT_URL = urljoin(BASE_URL, "/javascript_alerts")
    DROPDOWN_URL = urljoin(BASE_URL, "/dropdown")