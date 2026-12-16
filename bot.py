import asyncio
import logging
import os
import tempfile

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import FSInputFile, Message

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN", "9266817240:AAHroXPL6GYPTIueh-RcIchaxr9X2x-Z23g")

dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Salom! Menga rasm yuboring, men uni asl sifatida (fayl ko'rinishida) qaytarib beraman."
    )


@dp.message(F.photo)
async def handle_photo(message: Message, bot: Bot) -> None:
    photo = message.photo[-1]
    file_info = await bot.get_file(photo.file_id)

    ext = os.path.splitext(file_info.file_path or "")[1] or ".jpg"
    tmp_dir = tempfile.mkdtemp(prefix="tg_photo_bot_")
    file_path = os.path.join(tmp_dir, f"rasm_{photo.file_unique_id}{ext}")

    try:
        await bot.download_file(file_info.file_path, destination=file_path)
        document = FSInputFile(file_path, filename=f"rasm_{photo.file_unique_id}{ext}")
        await message.answer_document(
            document=document,
            caption="Mana rasmingiz fayl ko'rinishida.",
        )
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
        if os.path.isdir(tmp_dir):
            os.rmdir(tmp_dir)


@dp.message()
async def handle_other(message: Message) -> None:
    await message.answer("Iltimos, faqat rasm yuboring.")


async def main() -> None:
    if BOT_TOKEN == "BU_YERGA_BOT_TOKEN_YOZING" or not BOT_TOKEN:
        raise ValueError(
            "BOT_TOKEN o'rnatilmagan! Kod ichiga yoki muhit o'zgaruvchisiga token kiriting."
        )

    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
