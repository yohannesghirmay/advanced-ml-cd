
import asyncio
import time

import httpx
import pytest

from app.main import app


@pytest.mark.asyncio
async def test_concurrent_requests():

    transport = httpx.ASGITransport(app=app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as client:

        async def send_request(i):
            return await client.post(
                "/predict",
                json={"text": f"This is a great product {i}"}
            )

        start = time.perf_counter()

        responses = await asyncio.gather(
            *(send_request(i) for i in range(40))
        )

        elapsed = time.perf_counter() - start

    assert all(r.status_code == 200 for r in responses)
    assert elapsed < 15
