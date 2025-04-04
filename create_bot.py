from aiogram.dispatcher import Dispatcher
from aiogram.bot import Bot
from aiogram.contrib.fsm_storage.memory import MemoryStorage



storage = MemoryStorage()
TOKEN = "7599674869:AAF6NNqaOHEXJae5xZyzZFr8bsdLye_xiSU"
bot = Bot(TOKEN)
dp = Dispatcher(bot, storage=MemoryStorage())

admin_list = [907894764]