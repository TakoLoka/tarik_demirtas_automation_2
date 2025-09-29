import mimetypes
import requests
from .config import Config

# Simple API Operations configurations

class ApiClient:
    def __init__(self, base_url: str | None = None, token: str | None = None, timeout: float | None = None, extra_headers: dict | None = None):
        self.base_url = (base_url or Config.BASE_URL).rstrip("/")
        self.timeout = timeout if timeout is not None else Config.REQ_TIMEOUT
        self.session = requests.Session()

        # Default headers
        headers = {"Content-Type": "application/json"}
        
        self.session.headers.update(headers)

    def _url(self, path: str) -> str:
        if path.startswith("http://") or path.startswith("https://"):
            return path
        path = path.lstrip("/")
        return f"{self.base_url}/{path}"

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        # Ensure sensible timeout if not provided
        kwargs.setdefault("timeout", self.timeout)
        url = self._url(path)
        return self.session.request(method=method.upper(), url=url, **kwargs)
    
    def upload_empty_multipart(self, path: str, fields: dict | None = None):
        fields = fields or {}
        # `files={}` forces multipart/form-data; include `data=fields` for extra form fields if any
        return self.post(path, files={}, data=fields)

    def upload_file(self, path: str, file_path: str, field_name: str = "file", mime: str | None = None, extra_fields: dict | None = None):
        mime = mime or (mimetypes.guess_type(file_path)[0] or "application/octet-stream")
        with open(file_path, "rb") as f:
            files = {field_name: (file_path.split("/")[-1], f, mime)}
            return self.post(path, files=files, data=(extra_fields or {}))

    def get(self, path: str, **kwargs):    return self.request("GET", path, **kwargs)
    def post(self, path: str, **kwargs):   return self.request("POST", path, **kwargs)
    def put(self, path: str, **kwargs):    return self.request("PUT", path, **kwargs)
    def patch(self, path: str, **kwargs):  return self.request("PATCH", path, **kwargs)
    def delete(self, path: str, **kwargs): return self.request("DELETE", path, **kwargs)