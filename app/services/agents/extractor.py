import json

from app.services.groq_client import MODEL, TEMPERATURE, async_client

SYSTEM_PROMPT = """You are a sales call analyst specializing in identifying friction.
Given a transcript and a short summary, extract pain points and objections.
Return ONLY valid JSON with no extra text or markdown.

Shape:
{
  "pain_points": ["<string>", ...],
  "objections": ["<string>", ...]
}"""


async def run_extractor(transcript: str, summary: str) -> dict:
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
        raise ValueError("Extractor returned malformed JSON.")
    except Exception as e:
        raise RuntimeError(f"Extractor failed: {str(e)}")
