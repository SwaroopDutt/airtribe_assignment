import time
import logging

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware:
    """
    Logs method, path, status code, and duration for every request.
    Register via MIDDLEWARE in settings.py.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time
        logger.info(
            f'[{request.method}] {request.path} - {response.status_code} ({duration:.3f}s)'
        )

        return response
