from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards.main_menu_keyboard import get_main_menu_keyboard

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
    """
        🎁 Сделки с NFT-подарками

✨ Создай оффер и отправь его продавцу.
👇 Выбери, с чего начать:
        """,
        reply_markup=get_main_menu_keyboard(),
    )



