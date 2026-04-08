from fastapi import FastAPI
from file_organizer.api.routes import analytics

app = FastAPI(title="File Organizer API")

# Register routes
app.include_router(analytics.router)


@app.get("/")
def root():
    return {"message": "File Organizer API is running"}