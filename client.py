from aiogram.types import Message
from client_heandlers import info
import client_heandlers.client_keyboard
from create_bot import bot, dp
from client_heandlers import client_keyboard


@dp.message_handler(lambda message: message.text=="Теория")
async def teory_client(message: Message):
    await bot.send_message(message.from_user.id, text="Теория", reply_markup=client_heandlers.client_keyboard.client_theory)
    await message.delete()


@dp.message_handler(lambda message: message.text == "Кто такой Монти Холл")
async def who_is_monty(message: Message):
    chat_id = message.chat.id
    with open("photo/mh_photo1.webp", "rb") as photo:
        await bot.send_photo(chat_id, photo=photo)
    await bot.send_message(message.from_user.id, text=info.mh_biography)
    await message.delete()


@dp.message_handler(lambda message: message.text=="🔙Назад")
async def exit_to_main_menu(message: Message):
    await bot.send_message(message.from_user.id, text="Переход в главное меню", reply_markup=client_keyboard.client_menu)
    await message.delete()
