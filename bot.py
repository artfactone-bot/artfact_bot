import os
import asyncio
from aiogram import Bot, Dispatcher, types

TOKEN = os.getenv("TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Пользователь → бот → ТЕБЕ
@dp.message()
async def forward_to_admin(message: types.Message):
    await message.forward(ADMIN_ID)

# Ты → бот → пользователю
@dp.message(lambda m: m.chat.id == ADMIN_ID)
async def reply_to_user(message: types.Message):
    # Проверяем что ответ идёт на пересланное сообщение
    if message.reply_to_message and message.reply_to_message.forward_from:
        user_id = message.reply_to_message.forward_from.id
        await bot.send_message(user_id, message.text)
    else:
        await message.answer("❗ Ответьте командой REPLY на сообщение пользователя.")

async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
