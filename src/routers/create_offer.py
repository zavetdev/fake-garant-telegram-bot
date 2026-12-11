from aiogram import F, Router
from aiogram.types import CallbackQuery

from keyboards.create_offer_keyboard import get_create_offer_keyboard
from keyboards.main_menu_keyboard import get_main_menu_keyboard

router = Router()

@router.callback_query(F.data == "menu:create_offer")
async def create_offer(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.edit_text("""
    🤝 Сделки с подарками Telegram

🛒 Покупаешь? Выбери подарок и предложи свою цену.
🎁 Продаёшь? Укажи свой подарок и цену продажи.

Бот подготовит предложение со ссылкой, которой можно поделиться.

👇 Выбери свою сторону:
        """,
        reply_markup=get_create_offer_keyboard()
    )

@router.callback_query(F.data == "menu:back")
async def back_to_menu(callback: CallbackQuery) -> None:
    await callback.answer()

    await callback.message.edit_text(
        """
            🎁 Сделки с NFT-подарками

✨ Создай оффер и отправь его продавцу.
👇 Выбери, с чего начать:
            """,
        reply_markup=get_main_menu_keyboard()
    )