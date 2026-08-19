import time
import uuid
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RequestMonitorMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = str(uuid.uuid4())
        start_time = time.time()
        
        # Log thông tin đầu vào
        logger.info(f"Incoming Request: {request_id} - {request.method} {request.url.path}")
        
        response = await call_next(request)
        
        process_time = time.time() - start_time
        
        # Log thông tin đầu ra
        logger.info(f"Completed Request: {request_id} - Status: {response.status_code} - Time: {process_time:.4f}s")
        
        # Thêm header cho Frontend dễ debug
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time"] = str(process_time)
        
        return response