import asyncio
import aioschedule
import random
from aiogram import Bot, Dispatcher, types, F , html
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.enums import ParseMode
from aiogram.fsm.context import FSMContext
from aiogram.enums.chat_type import ChatType




from secret import token, group


# ==== НАСТРОЙКИ ====
TELEGRAM_TOKEN = token[0]
GROUP_ID = group[0]

# Создаём экземпляры бота и диспетчера
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

# Обработчик команды /start
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    kb = [
        [types.KeyboardButton(text="url")],
        [types.KeyboardButton(text="pepe")],
        [types.KeyboardButton(text="vid")]
        
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=kb,resize_keyboard=True)
    await message.answer("pepe", reply_markup=keyboard)

# Обработчики текстового сообщения
@dp.message(F.text == "url")
async def cmd_pii(message: types.Message):
    photo = "https://i.pinimg.com/originals/b6/38/17/b6381725a8dd73e012ea18e13dd4857b.jpg"
    await message.answer_photo(photo)


# Поиск видео
class Form(StatesGroup):
    waiting_for_name = State()


@dp.message(F.text == "vid")
async def cmd_heand_vid(message: types.Message, state: FSMContext):
    await message.answer("введи название видео")
    await state.set_state(Form.waiting_for_name)


@dp.message(Form.waiting_for_name)
async def cmd_search_vid(message:types.Message, state: FSMContext):
    video = message.text
    await message.answer(f"@vid {video}")
    await state.clear



# URL SoundCloud
@dp.message(F.text == "pepe")
async def cmd_pii(message: types.Message):
    urlsc = "https://soundcloud.com/djfpvdrone"
    await message.answer(f"Hello, {html.bold(html.quote(message.from_user.full_name))} this is for you {urlsc}" , parse_mode=ParseMode.HTML)



# ID стикеров    
@dp.message()
async def echo(message:types.Sticker):
    await message.answer(f"ID : {message.stiker.field_id}")


# Сообщение по расписанию
MESSAGE_TEXT = "Доброе утро, группа!"

async def send_scheduled_message():
    await bot.send_message(chat_id=GROUP_ID, text=MESSAGE_TEXT)


async def scheduler():
    aioschedule.every().day.at("09:00").do(send_scheduled_message)  # Время по серверу
    while True:
        await aioschedule.run_pending()
        await asyncio.sleep(1)


# Рандомный участник
group_members = set()

@dp.message(F.new_chat_members, F.chat.type == ChatType.SUPERGROUP)
async def on_new_member(message: types.Message):
    for member in message.new_chat_members:
        group_members.add(member.id)
        await message.answer(f"{member.full_name} добавлен в список участников.")

@dp.message(Command("randomuser"))
async def pick_random_user(message: types.Message):
    if not group_members:
        await message.answer("Список участников пуст.")
        return
    user_id = random.choice(list(group_members))
    await message.answer(f"🎯 Случайный участник: [user](tg://user?id={user_id})", parse_mode="Markdown")
















# ==== ЗАПУСК ====
async def main():
    print("starting...")
    await dp.start_polling(bot), scheduler()

if __name__ == "__main__":
    asyncio.run(main())
