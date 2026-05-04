from fastapi import APIRouter
from pydantic import BaseModel
from pipeline import pipeline

router = APIRouter()

class URLRequest(BaseModel):
    url: str


@router.post("/pipeline")
def run_pipeline_api(request: URLRequest):

    pipeline(request.url)

    return {
        "status": "success",
        "message": "Pipeline executed"
    }