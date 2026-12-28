import asyncio
from importlib.metadata import files
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram import Bot, Dispatcher
from aiogram.types import Message, FSInputFile, KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram import F
from aiogram.filters import Command
def buttons():
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text = "Начать чат", callback_data = "start_chat"), InlineKeyboardButton(text = "Очистить чат", callback_data = "clear_chat"))
    return builder.as_markup()