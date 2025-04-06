from client_heandlers import info
from aiogram.utils import executor
from create_bot import dp, bot
from aiogram.types import Message
import sqldb as db
from client_heandlers.client_keyboard import client_menu
from game import game_sql
#TODO ссылка на бот: https://t.me/MontyHallExplainer_bot
#TODO для получении админки запустите бота, введмте команду /show_id и вставьтее ее в create_bot.admin_list

async def on_startup(_):
    db.sql_start()
    game_sql.sql_game_start()
    print("successfully")

from client_heandlers import fsm
import client
import admin
from game import game_client_heandlers

@dp.message_handler(commands=["start"])
async def start(message: Message) -> None:
    await bot.send_message(message.from_user.id, text=info.textProba, reply_markup=client_menu)
    await message.delete()

if __name__ == '__main__':
    executor.start_polling(dispatcher=dp, skip_updates=True, on_startup=on_startup)



