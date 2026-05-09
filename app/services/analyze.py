import asyncio

from app.services.agents.extractor import run_extractor
from app.services.agents.sentiment import run_sentiment
from app.services.agents.summarizer import run_summarizer
from app.services.agents.synthesizer import run_synthesizer
from app.services.retry import with_retry


async def analyze_transcript(transcript: str) -> dict:
    summary_result = await with_retry(run_summarizer, transcript)
    summary = summary_result["summary"]

    extraction_result, sentiment_result = await asyncio.gather(
        with_retry(run_extractor, transcript, summary),
        with_retry(run_sentiment, transcript, summary),
    )

    synthesis_result = await with_retry(
        run_synthesizer,
        summary=summary,
        pain_points=extraction_result["pain_points"],
        objections=extraction_result["objections"],
        sentiment=sentiment_result["sentiment"],
    )

    return {
        "summary": summary,
        "pain_points": extraction_result["pain_points"],
        "objections": extraction_result["objections"],
        "sentiment": sentiment_result["sentiment"],
        "win_probability": synthesis_result["win_probability"],
        "next_action": synthesis_result["next_action"],
    }
