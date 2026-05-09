import json

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.services.analyze import analyze_transcript
from db.database import get_db
from db.models import Analysis

router = APIRouter()


class TranscriptRequest(BaseModel):
    transcript: str


@router.post("/analyze")
async def analyze(request: TranscriptRequest, db: Session = Depends(get_db)):
    if not request.transcript.strip():
        return JSONResponse(status_code=400, content={"error": "Transcript cannot be empty."})
    try:
        result = await analyze_transcript(request.transcript)

        db.add(Analysis(
            transcript=request.transcript,
            summary=result["summary"],
            pain_points=json.dumps(result["pain_points"]),
            objections=json.dumps(result["objections"]),
            next_action=result["next_action"],
            sentiment_rep=result["sentiment"]["rep"],
            sentiment_customer=result["sentiment"]["customer"],
            win_probability=result["win_probability"],
        ))
        db.commit()

        return result
    except ValueError as e:
        return JSONResponse(status_code=422, content={"error": str(e)})
    except RuntimeError as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
