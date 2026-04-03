from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors(), "body": await request.body()},
    )


app = FastAPI()
app.include_router(user_router)


class FileCreateRequest(BaseModel):
    filename: str
    content: str


class FileCreateResponse(BaseModel):
    status: str
    file: str


@app.get("/")
async def root():
    return {"message": "CodeAgent API läuft. Siehe /docs für die API-Dokumentation."}


@app.post("/create-file/", response_model=FileCreateResponse)
async def create_file(req: FileCreateRequest):
    safe_filename = os.path.basename(req.filename)
    file_path = os.path.join("generated_files", safe_filename)
    os.makedirs("generated_files", exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(req.content)
    return {"status": "success", "file": file_path}
curl -X POST "http://localhost:50001/create-file/" \
  -H "accept: application/json" \
  -H "Content-Type: application/json" \
  -d '{"filename": "setup.sh", "content": "#!/bin/bash\n..."}'