from requests import Session

class ApiUtils:
    def __init__(self, url: str, headers=None):
        if headers is None:
            headers = {}

        self.session = Session()
        self.session.headers.update(headers)
        self._url = url

    def get(self, endpoint_url, **kwargs):
        return self.session.get(self._url + endpoint_url, **kwargs)

    def post(self, endpoint_url, data=None, json=None, **kwargs):
        return self.session.post(
            self._url + endpoint_url,
            data,
            json,
            **kwargs
        )
