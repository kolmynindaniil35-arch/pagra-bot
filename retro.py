import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart

BOT_TOKEN = "9108607704:AAFkKqQgECZ3PaKhVc3rheZuWZ97jKSHUDE"
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Временное хранилище (в оперативной памяти)
# В реальном проекте лучше использовать базу данных
FILES = {} 
COUNTER = 1

@dp.message(F.video | F.document)
async def get_video_link(message: types.Message):
    global COUNTER
    if message.video:
        file_id = message.video.file_id
    else:
        file_id = message.document.file_id
    
    # Генерируем короткий ключ, например "f1", "f2", "f3"
    key = f"f{COUNTER}"
    FILES[key] = file_id
    COUNTER += 1
    
    link = f"https://t.me/issuance_by_pagra_bot?start={key}"
    await message.answer(f"Твоя ссылка готова:\n`{link}`\n\nКидай её в канал.", parse_mode="Markdown")

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    args = message.text.split(maxsplit=1)
    if len(args) > 1:
        key = args[1] # Получаем ключ (например, "f1")
        
        if key in FILES:
            file_id = FILES[key]
            try:
                # Пытаемся отправить как видео
                sent_msg = await message.answer_video(video=file_id, caption="⛧ Твой файл.")
                await asyncio.sleep(10)
                await sent_msg.delete()
            except Exception:
                try:
                    # Если не вышло как видео, отправляем как документ
                    sent_msg = await message.answer_document(document=file_id, caption="⛧ Твой файл.")
                    await asyncio.sleep(10)
                    await sent_msg.delete()
                except Exception as e:
                    await message.answer(f"Ошибка: {e}")
        else:
            await message.answer("Файл не найден. Возможно, бот перезапускался.")
    else:
        await message.answer("НЯ")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
