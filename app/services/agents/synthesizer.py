import json

from app.services.groq_client import MODEL, TEMPERATURE, async_client

SYSTEM_PROMPT = """You are a senior sales strategist. Given structured analysis of a sales call, determine the win probability and recommend a concrete next action.
Return ONLY valid JSON with no extra text or markdown.

Shape:
{
  "win_probability": <integer 0-100>,
  "next_action": "<specific recommended action>"
}"""


async def run_synthesizer(summary: str, pain_points: list, objections: list, sentiment: dict) -> dict:
    user_content = (
        f"Summary: {summary}\n"
        f"Pain points: {pain_points}\n"
        f"Objections: {objections}\n"
        f"Sentiment: {sentiment}"
    )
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
        raise ValueError("Synthesizer returned malformed JSON.")
    except Exception as e:
        raise RuntimeError(f"Synthesizer failed: {str(e)}")
