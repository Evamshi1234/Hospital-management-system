
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from fastapi.responses import HTMLResponse

# Import application routers
from app.routers import (
    departments,
    doctors,
    patients,
    appointments,
    bills
)

# Initialize FastAPI application
app = FastAPI(
    title="Hospital Management System API",
    description="Backend API for Hospital Management System using FastAPI and MySQL.",
    version="1.0.0"
)

# Custom Swagger UI documentation
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title="Hospital Management System API Documentation",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_favicon_url="/favicon.ico"
    )


# Custom OpenAPI schema
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Hospital Management System API",
        version="1.0.0",
        description="Backend API for Hospital Management System using FastAPI and MySQL.",
        routes=app.routes,
    )
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Root endpoint
@app.get("/", tags=["General"])
def home():
    return {
        "message": "Welcome to Hospital Management System API",
        "status": "Running",
        "version": "1.0.0"
    }


# Health check endpoint
@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "healthy",
        "application": "Hospital Management System"
    }


# Register application routers

app.include_router(
    departments.router,
    prefix="/departments",
    tags=["Departments"]
)

app.include_router(
    doctors.router,
    prefix="/doctors",
    tags=["Doctors"]
)

app.include_router(
    patients.router,
    prefix="/patients",
    tags=["Patients"]
)

app.include_router(
    appointments.router,
    prefix="/appointments",
    tags=["Appointments"]
)

app.include_router(
    bills.router,
    prefix="/bills",
    tags=["Billing"]
)


# Startup event
@app.on_event("startup")
def startup_event():
    print("Hospital Management System API started successfully!")


# Shutdown event
@app.on_event("shutdown")
def shutdown_event():
    print("Hospital Management System API stopped.")

