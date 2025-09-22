from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
import jwt

from app.core.config import get_settings

class AuthMiddleware(BaseHTTPMiddleware):

    urlsToSkip = ["/auth/signup", "/auth/login", "/docs", "/redoc", "/openapi.json", "/"]

    async def dispatch(self, request: Request, call_next):
        if request.url.path in self.urlsToSkip:  
            return await call_next(request)

        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return JSONResponse(status_code=401, content={"detail": "Not authenticated"})

        token = auth_header.split(" ")[1]
        try:
            payload = jwt.decode(token, get_settings().SECRET_KEY, algorithms=["HS256"])
            request.state.user = payload
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")

        return await call_next(request)
