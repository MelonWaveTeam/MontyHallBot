from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram.dispatcher import FSMContext
from aiogram.types import Message
from aiogram.dispatcher.filters import Text
from create_bot import dp
from .MH_iter import moanty_hall_strateg
import time
import sqldb as db
from aiogram.dispatcher.filters import Command


class MHState(StatesGroup):
    choose_strategy = State()
    enter_iterations = State()


@dp.message_handler(Text(equals="Проверка на практике"))
async def start_simulation(message: Message):
    await message.answer("Выберите стратегию:\n1 — сменить дверь\n2 — остаться при своём выборе")
    await MHState.choose_strategy.set()


@dp.message_handler(state=MHState.choose_strategy)
async def get_strategy(message: Message, state: FSMContext):
    if message.text not in ["1", "2"]:
        return await message.answer("Только 1 или 2. Попробуйте снова.")
    await state.update_data(strategy=int(message.text))
    await message.answer("Введите количество итераций (например: 1000), чем больше число тем дольше ждать, для выхода воспользуйтесь коммандой /cancel")
    await MHState.enter_iterations.set()


@dp.message_handler(state=MHState.enter_iterations)
async def get_iterations(message: Message, state: FSMContext):
    if not message.text.isdigit():
        return await message.answer("Введите только число.")
    iterations = int(message.text)
    data = await state.get_data()
    strategy = data['strategy']
    user_id = message.from_user.id

    result = moanty_hall_strateg(iterations, strategy)
    await message.answer(f"Результат:\n{result}")


    true_part = result.split("True: ")[1].split(",")[0]
    false_part = result.split("False: ")[1].split(",")[0]
    win_percent = result.split("Win: ")[1]

    operation_id = int(time.time())
    save_data = {
        'operation_id': operation_id,
        'user_id': user_id,
        'iterr_amount': iterations,
        'vin': win_percent.strip('%'),
        'lose': round(100 - float(win_percent.strip('%')), 2)
    }

    async with state.proxy() as d:
        d.clear()
        d.update(save_data)

    await db.sql_add(state)
    await state.finish()


@dp.message_handler(Command("cancel"), state="*")
async def cancel_handler(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None:
        return

    await state.finish()
    await message.answer("Выход из проверки.")