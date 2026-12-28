import httpx
from aiogram.enums import ParseMode
import telegramify_markdown
from keyboard.main_keyboard import buttons
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from servises.chat_servise import process_message, clear_chat
router = Router()
@router.message(Command("start"))
async def start(message : Message):
    await message.answer("Привет! Это ИИ-помощник Qwen. Чем я могу помочь?", reply_markup = buttons())


@router.callback_query(F.data == "start_chat")
async def answer(callback: CallbackQuery):
    await callback.message.answer("Введите ваше текстовое смс нише:")


@router.message(F.text)
async def chat(message: Message):
    await message.bot.send_chat_action(chat_id = message.chat.id, action = "typing")
    try:
        answer = await process_message(user_id = message.from_user.id, text = message.text)
        new_answer = telegramify_markdown.markdownify(answer)

        for i in range(0, len(new_answer), 4096):
            await message.answer(new_answer[i:i + 4096], parse_mode = ParseMode.MARKDOWN_V2)

    except httpx.HTTPError:
        await message.answer("Не удалось получить ответ от ИИ.")


@router.callback_query(F.data == "clear_chat")
async def clear_chat(callback : CallbackQuery):
    user_id = callback.from_user.id
    if clear_chat(user_id):
        await callback.message.answer("История диалога очищена!", reply_markup = buttons())
    else:
        await callback.message.answer("У вас еще нет истории чата", reply_markup = buttons())