from aiogram.types import Message
from client_heandlers.info import *
import client_heandlers.client_keyboard
from create_bot import bot, dp
from client_heandlers import client_keyboard


@dp.message_handler(lambda message: message.text=="Теория")
async def teory_client(message: Message):
    await bot.send_message(message.from_user.id, text="Теория", reply_markup=client_heandlers.client_keyboard.client_theory)
    await message.delete()


@dp.message_handler(lambda message: message.text=="Кто такой Монти Холл")
async def who_is_monty(message: Message):
    chat_id = message.chat.id
    with open("photo/mh_photo1.webp", "rb") as photo:
        await bot.send_photo(chat_id, photo=photo)
    await bot.send_message(message.from_user.id, text=mh_biography)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Условие задачи")
async def problem_statement(message: Message):
    await bot.send_message(message.from_user.id, text=problem_statemen_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Почему это парадокс")
async def why_paradox(message: Message):
    await bot.send_message(message.from_user.id, text=why_paradox_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Почему это важно")
async def why_important(message: Message):
    await bot.send_message(message.from_user.id, text=why_important_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Где приминяется")
async def where_applied(message: Message):
    await bot.send_message(message.from_user.id, text=where_applied_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Почему люди ошибаются")
async def why_are_they_wrong(message: Message):
    await bot.send_message(message.from_user.id, text=why_are_they_wrong_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Доп. материалы")
async def additional_materials(message: Message):
    await bot.send_message(message.from_user.id, text="Вот еще материалы, которые могут вам помочь", reply_markup=client_keyboard.additional_materials_btn)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Смешные случаи")
async def funny_moments(message: Message):
    await bot.send_message(message.from_user.id, text="Несколько забавных случаев", reply_markup=client_keyboard.funny_momants_btn)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Простые объяснения")
async def simple_explanation(message: Message):
    await bot.send_message(message.from_user.id, text="Простые объяснения", reply_markup=client_keyboard.simple_explanation_btn)
    await message.delete()

@dp.message_handler(lambda message: message.text=="🔙Назад")
async def exit_to_main_menu(message: Message):
    await bot.send_message(message.from_user.id, text="Переход в главное меню", reply_markup=client_keyboard.client_menu)
    await message.delete()
