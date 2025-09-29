import pytest
from utils.config import Config
from utils.api_client import ApiClient

def pytest_addoption(parser):
    parser.addoption("--base-url", action="store", help="Override BASE_URL from .env")
    parser.addoption("--timeout", action="store", type=float, help="Override REQUEST_TIMEOUT from .env")

@pytest.fixture(scope="session")
def settings(pytestconfig):
    # Pytest config for default options
    class S:
        BASE_URL = (pytestconfig.getoption("--base-url") or Config.BASE_URL).rstrip("/")
        REQUEST_TIMEOUT = pytestconfig.getoption("--timeout") or Config.REQUEST_TIMEOUT
    return S

@pytest.fixture(scope="session")
def api(settings):
    # Single API client reused across tests
    return ApiClient(
        base_url=settings.BASE_URL,
        timeout=settings.REQUEST_TIMEOUT,
    )