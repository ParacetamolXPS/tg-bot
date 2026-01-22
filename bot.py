# TG бот-предложка для Twitch стримера
# Функции:
# - Зрители отправляют текст / фото / видео
# - Всё приходит стримеру
# - Стример может листать и показывать на стриме

# УСТАНОВКА:
# pip install aiogram==2.25.1

import logging
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import ContentType

API_TOKEN = "TOKEN_BOT"
STREAMER_ID = 123456789  # Telegram ID стримера

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    if message.from_user.id == STREAMER_ID:
        await message.answer("Ты стример. Тебе будут приходить все предложения 👑")
    else:
        await message.answer(
            "📩 Предложка стримера\n\n"
            "Сюда можно отправить:\n"
            "• Видео\n"
            "• Фото\n"
            "• Текстовые предложения\n\n"
            "Всё это стример сможет посмотреть на стриме 👀"
        )

@dp.message_handler(content_types=ContentType.TEXT)
async def text_handler(message: types.Message):
    if message.from_user.id == STREAMER_ID:
        return

    await bot.send_message(
        STREAMER_ID,
        f"📩 Новое текстовое предложение\n"
        f"От: @{message.from_user.username}\n\n"
        f"{message.text}"
    )

@dp.message_handler(content_types=ContentType.PHOTO)
async def photo_handler(message: types.Message):
    if message.from_user.id == STREAMER_ID:
        return

    await bot.send_photo(
        STREAMER_ID,
        message.photo[-1].file_id,
        caption=f"📸 Фото от @{message.from_user.username}"
    )

@dp.message_handler(content_types=ContentType.VIDEO)
async def video_handler(message: types.Message):
    if message.from_user.id == STREAMER_ID:
        return

    await bot.send_video(
        STREAMER_ID,
        message.video.file_id,
        caption=f"🎬 Видео от @{message.from_user.username}"
    )

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
