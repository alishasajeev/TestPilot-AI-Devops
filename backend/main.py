
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel

from backend.analyzer import analyze_requirement
from backend.test_generator import generate_test_scenarios
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="TestPilot AI",
    description="Requirement Intelligence Module",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request model
class RequirementInput(BaseModel):
    requirement: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to TestPilot AI Requirement Intelligence",
        "status": "running"
    }


# Requirement analysis endpoint
@app.post("/analyze")
def analyze_and_generate(data: RequirementInput):

    try:
        # Analyze the submitted requirement
        analysis = analyze_requirement(data.requirement)

        # Generate test scenarios
        scenarios = generate_test_scenarios(analysis)

        # Return complete results
        return {
            "status": "success",
            "analysis": analysis,
            "test_scenarios": scenarios,
            "total_scenarios": len(scenarios)
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@app.post("/analyze-file")
async def analyze_requirement_file(
    file: UploadFile = File(...)
):

    # Check file extension
    if not file.filename or not file.filename.lower().endswith(".txt"):
        raise HTTPException(
            status_code=400,
            detail="Only .txt files are supported."
        )

    # Read uploaded file
    content = await file.read()

    # Check file size (maximum 1 MB)
    if len(content) > 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 1 MB."
        )

    # Decode file content
    try:
        requirement = content.decode("utf-8").strip()
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="File must contain valid UTF-8 text."
        )

    # Validate requirement
    if not requirement:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    try:
        # Analyze extracted requirement
        analysis = analyze_requirement(requirement)

        # Generate test scenarios
        scenarios = generate_test_scenarios(analysis)

        return {
            "status": "success",
            "filename": file.filename,
            "analysis": analysis,
            "test_scenarios": scenarios,
            "total_scenarios": len(scenarios)
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    finally:
        await file.close()
