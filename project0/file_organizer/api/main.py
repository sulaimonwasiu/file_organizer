from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from file_organizer.api.routes import analytics, files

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
app.include_router(files.router, prefix="/api")

# Serve dashboard static files
app.mount("/static", StaticFiles(directory="file_organizer/dashboard"), name="static")

#uvicorn file_organizer.api.main:app --host 127.0.0.1 --port 8001 --reload

@app.get("/")
def root():
    return {"message": "File Organizer API is running"}

@app.get("/dashboard")
def dashboard():
    return FileResponse("file_organizer/dashboard/index.html")