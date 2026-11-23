import requests

from config.settings import API_BASE_URL, DEFAULT_TIMEOUT


class APIClient:

    def __init__(self):
        self.base_url = API_BASE_URL.rstrip("/")
        self.timeout = DEFAULT_TIMEOUT
        self.session = requests.Session()

        if not self.base_url:
            raise ValueError("API_BASE_URL tanımlanmamış!")

    def _build_url(self, endpoint):
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def get(self, endpoint, **kwargs):
        return self.session.get(
            self._build_url(endpoint),
            timeout=self.timeout,
            **kwargs
        )

    def post(self, endpoint, **kwargs):
        return self.session.post(
            self._build_url(endpoint),
            timeout=self.timeout,
            **kwargs
        )

    def put(self, endpoint, **kwargs):
        return self.session.put(
            self._build_url(endpoint),
            timeout=self.timeout,
            **kwargs
        )

    def patch(self, endpoint, **kwargs):
        return self.session.patch(
            self._build_url(endpoint),
            timeout=self.timeout,
            **kwargs
        )

    def delete(self, endpoint, **kwargs):
        return self.session.delete(
            self._build_url(endpoint),
            timeout=self.timeout,
            **kwargs
        )

    def set_token(self, token):
        self.session.headers.update({
            "Authorization": f"Bearer {token}"
        })

    def clear_token(self):
        self.session.headers.pop("Authorization", None)