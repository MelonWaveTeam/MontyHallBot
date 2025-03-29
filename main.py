from client_heandlers import info
from aiogram.utils import executor
from create_bot import dp, bot
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup
# from client_heandlers.MH_iter import moanty_hall_strateg
import sqldb as db


async def on_startup(_):
    db.sql_start()
    print("successfully")


@dp.message_handler(commands=["start"])
async def start(message: Message) -> None:
    await bot.send_message(message.from_user.id, text=info.textProba)


@dp.message_handler(commands=["", ""])
async def mh_probability() -> None:
    pass

if __name__ == '__main__':
    executor.start_polling(dispatcher=dp, skip_updates=True, on_startup=on_startup)



