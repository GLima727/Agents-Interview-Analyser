import json

from app.services.groq_client import MODEL, TEMPERATURE, async_client

SYSTEM_PROMPT = """You are a sentiment analysis specialist for sales calls.
Given a transcript and a short summary, assess the emotional tone of the rep and the customer.
Return ONLY valid JSON with no extra text or markdown.

Shape:
{
  "sentiment": {
    "rep": "<positive|neutral|negative>",
    "customer": "<positive|neutral|negative>"
  }
}"""


async def run_sentiment(transcript: str, summary: str) -> dict:
    user_content = f"Summary:\n{summary}\n\nTranscript:\n{transcript}"
    try:
        completion = await async_client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
            temperature=TEMPERATURE,
        )
        raw = completion.choices[0].message.content.strip()
        return json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("Sentiment agent returned malformed JSON.")
    except Exception as e:
        raise RuntimeError(f"Sentiment agent failed: {str(e)}")
