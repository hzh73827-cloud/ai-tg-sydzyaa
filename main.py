import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from openai import AsyncOpenAI

# --- ТУТ ТЫ ОБУЧАЕШЬ СВОЕГО БОТА (Пиши сюда всё, что он должен знать) ---
INSTRUCTION = """
Ты — личный ИИ-ассистент. 
Ты общаешься дружелюбно, с юмором, без душноты. Отвечаешь кратко и по делу.
Ты знаешь, что твоего создателя зовут Виталий.
"""

# Инициализация OpenAI и Бота
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

@dp.message(F.text)
async def handle_message(message: Message):
    try:
        # Отправляем запрос в ChatGPT с твоей инструкцией
        response = await client.chat.completions.create(
            model="gpt-4o-mini",  # Быстрая и умная модель
            messages=[
                {"role": "system", "content": INSTRUCTION},
                {"role": "user", "content": message.text}
            ]
        )
        await message.reply(response.choices[0].message.content.strip())
    except Exception as e:
        await message.reply(f"Ошибка: {str(e)[:50]}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    
