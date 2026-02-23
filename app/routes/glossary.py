# app/routes/glossary.py (FIXED)

from fastapi import APIRouter
from app.models.schemas import ExplanationRequest, ExplanationResponse
from app.chains.glossary_chain import get_glossary_response

router = APIRouter(prefix="/api", tags=["glossary"])

@router.post("/glossary", response_model=ExplanationResponse)
def get_glossary(request: ExplanationRequest):
    # 1. Get the full ExplanationResponse object from LangChain
    response_object = get_glossary_response(message=request.term, language=request.language)
    
    # 2. Return it directly! FastAPI/Pydantic handle the rest.
    return response_object