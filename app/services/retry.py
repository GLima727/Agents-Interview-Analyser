import asyncio
import os


MAX_RETRIES = int(os.getenv("AGENT_MAX_RETRIES", "2"))


async def with_retry(coro_fn, *args, max_attempts: int = MAX_RETRIES, **kwargs):
    last_error = None
    for attempt in range(max_attempts):
        try:
            return await coro_fn(*args, **kwargs)
        except (ValueError, RuntimeError) as e:
            last_error = e
            if attempt < max_attempts - 1:
                await asyncio.sleep(0.5)
    raise last_error
