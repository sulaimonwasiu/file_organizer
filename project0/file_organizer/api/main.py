from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from file_organizer.api.routes import analytics

app = FastAPI(title="File Organizer API")


#CORS
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(analytics.router)

# Serve dashboard static files
app.mount("/static", StaticFiles(directory="file_organizer/dashboard"), name="static")

@app.get("/")
def root():
    return {"message": "File Organizer API is running"}

@app.get("/dashboard")
def dashboard():
    return FileResponse("file_organizer/dashboard/index.html")