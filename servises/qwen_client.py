import httpx

ollama_url = "http://localhost:11434/api/chat"
model = "qwen3:4b"


async def generate_response(messages: list[dict]) -> str:
       async with httpx.AsyncClient(timeout = 120.0) as client:
        response = await client.post(ollama_url, json={"model": model,
                                                       "messages": messages,
                                                       "stream": False})


        response.raise_for_status()

        data = response.json()
        return data["message"]["content"]