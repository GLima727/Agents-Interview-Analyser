import json

from app.services.groq_client import MODEL, TEMPERATURE, async_client

SYSTEM_PROMPT = """You are a concise sales call summarizer.
Given a transcript, return ONLY valid JSON with no extra text or markdown.

Shape:
{ "summary": "<2-3 sentence summary of the call>" }"""


async def run_summarizer(transcript: str) -> dict:
    try:
        completion = await async_client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Transcript:\n{transcript}"},
            ],
            temperature=TEMPERATURE,
        )
        raw = completion.choices[0].message.content.strip()
        return json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("Summarizer returned malformed JSON.")
    except Exception as e:
        raise RuntimeError(f"Summarizer failed: {str(e)}")
