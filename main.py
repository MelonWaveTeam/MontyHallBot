from client_heandlers import info
from aiogram.utils import executor
from create_bot import dp, bot
from aiogram.types import Message
#from client_heandlers.MH_iter import moanty_hall_strateg
import sqldb as db
from client_heandlers.client_keyboard import client_menu



async def on_startup(_):
    db.sql_start()
    print("successfully")

from client_heandlers import fsm
import client

@dp.message_handler(commands=["showtest"])
async def show_all_results(message: Message):
    await bot.send_message(message.from_user.id, text=db.sql_show_all_result())


@dp.message_handler(commands=["start"])
async def start(message: Message) -> None:
    await bot.send_message(message.from_user.id, text=info.textProba, reply_markup=client_menu)
    await message.delete()





if __name__ == '__main__':
    executor.start_polling(dispatcher=dp, skip_updates=True, on_startup=on_startup)



