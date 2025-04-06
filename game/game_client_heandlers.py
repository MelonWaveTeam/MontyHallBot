from .game_back import *
from create_bot import dp, bot
from aiogram.types import Message, InputFile
from aiogram.dispatcher import FSMContext
from .game_keyboard import *
from .game_fsm import GameFSM

@dp.message_handler(lambda message: message.text == "Игра")
async def start_game_keyboard(message: Message):
    img = f"game/photo/koza(000).png"
    photo = InputFile(img)
    await bot.send_photo(message.from_user.id, photo=photo, caption="Готовы поиграть?", reply_markup=game_start_btn)
    await message.delete()

@dp.message_handler(lambda message: message.text == "Начать", state=None)
async def process_start(message: Message, state: FSMContext):
    game = start_game()
    await state.update_data(game=game)
    await bot.send_message(message.from_user.id, "Выберите одну из дверей:", reply_markup=game_door_choice_btn)
    await GameFSM.waiting_for_choice.set()

@dp.message_handler(lambda m: m.text.startswith("Дверь"), state=GameFSM.waiting_for_choice)
async def process_door_choice(message: Message, state: FSMContext):
    choice = int(message.text[-1])
    data = await state.get_data()
    game = data['game']
    game = do_player_choise(game, choice)
    game = open_door(game)
    await state.update_data(game=game)

    remaining = list({1, 2, 3} - {game['player_choice'], game['open_door']})[0]

    doors = [0, 0, 0]
    doors[game['open_door'] - 1] = 1
    img = f"game/photo/koza({doors[0]}{doors[1]}{doors[2]}).png"
    photo = InputFile(img)

    caption = f"Вы выбрали дверь {choice}.\n" \
              f"Я открыл дверь {game['open_door']} — за ней коза.\n" \
              f"Хотите поменять выбор на дверь {remaining}?"

    await bot.send_photo(message.chat.id, photo, caption=caption, reply_markup=game_change_door_btn)
    await GameFSM.waiting_for_switch.set()

@dp.message_handler(lambda m: m.text in ["Да", "Нет"], state=GameFSM.waiting_for_switch)
async def process_switch(message: Message, state: FSMContext):
    switch = message.text == "Да"
    data = await state.get_data()
    game = player_final_decision(data['game'], switch)
    result = check_result(game)

    doors = [0, 0, 0]

    doors[game['open_door'] - 1] = 1

    if game['final_choice'] == game['win_door']:
        doors[game['final_choice'] - 1] = 2
    else:
        doors[game['final_choice'] - 1] = 1

    img = f"game/photo/koza({doors[0]}{doors[1]}{doors[2]}).png"

    try:
        photo = InputFile(img)
    except FileNotFoundError:
        await message.answer("Картинка не найдена: " + img)
        await state.finish()
        return

    if result:
        result_text = "Вы выиграли приз!"
    else:
        result_text = f"Увы, приз был за дверью {game['win_door']}."

    caption = f"Вы выбрали дверь {game['final_choice']}.\n{result_text}"
    await bot.send_photo(message.chat.id, photo, caption=caption, reply_markup=game_start_btn)
    await state.finish()
