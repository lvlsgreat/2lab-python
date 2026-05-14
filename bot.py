import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

API_TOKEN = "8733431821:AAEcX36eeX12Gm6f7elsbgnxCKbSBDMb_9Q"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


def load_stop_words():
    with open("stop_words.txt", "r", encoding="utf-8") as file:
        return [word.strip().lower() for word in file]

stop_words = load_stop_words()


def replace_stop_words(text):
    replacements = {
        "дурак": "умный",
        "глупый": "разумный",
        "идиот": "человек"
    }

    words = text.split()
    new_words = []
    warning = False

    for word in words:
        if word.lower() in replacements:
            new_words.append(replacements[word.lower()])
            warning = True
        else:
            new_words.append(word)

    return " ".join(new_words), warning


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Бот фильтрации стоп-слов работает")


@dp.message()
async def handle_message(message: types.Message):
    new_text, warning = replace_stop_words(message.text)

    if warning:
        await message.answer(
            "Найдены стоп-слова!\n"
            f"Исправленный текст:\n{new_text}"
        )
    else:
        await message.answer("Стоп-слов нет")

 
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())