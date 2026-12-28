from servises.qwen_client import generate_response
histories: dict[int, list[dict]] = {}

system_promt = "Ты полезный ИИ-помощник. Отвечай на русском языке."
max_history = 20


async def process_message(user_id: int, text: str) -> str:
    history = histories.get(user_id, [])
    messages = [{"role": "system", "content": system_promt}, *history, {"role": "user", "content": text}]
    answer = await generate_response(messages)
    history.append({"role": "user", "content": text})
    history.append({"role": "assistant", "content": answer})
    histories[user_id] = history[-max_history:]
    return answer
async def clear_chat(user_id: int):
    try:
       histories[user_id].clear()
       return True
    except:
       return  False