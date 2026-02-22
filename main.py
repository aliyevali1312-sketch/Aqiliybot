import asyncio
from os import getenv

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from buttons import menu
load_dotenv()
TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Assalomu alaykum,{message.from_user.full_name}!\nbugungi kayfiyatizni bilsak boladimi 😊",reply_markup=menu)


@dp.callback_query()
async def ans(callback:CallbackQuery):
    if callback.data=="diyzuf1":
        await callback.answer()
        await callback.message.answer("Ma shaa Alloh!Doyim shunday kulib yuring")
    elif callback.data=="diyzuf2":
        await callback.answer()
        await callback.message.answer("Demak hali choy ichmagan ekansizda ☕")
    elif callback.data == "diyzuf3":
        await callback.answer()
        await callback.message.answer("Hafa bolmaning 😄")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

