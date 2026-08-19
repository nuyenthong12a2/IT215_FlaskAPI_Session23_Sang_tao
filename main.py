from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from middleware.request_middleware import RequestMonitorMiddleware
from routers import auth_router, resource_router

app = FastAPI(title="Secure Assignment Portal")


origins = [
    "http://localhost:3000",
    "https://myfrontend.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.add_middleware(RequestMonitorMiddleware)

# Đăng ký các module
app.include_router(auth_router.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(resource_router.router, prefix="/api/assignments", tags=["Assignments"])

@app.get("/health")
def health_check():
    return {"status": "ok", "system": "Secure Learning Portal"}