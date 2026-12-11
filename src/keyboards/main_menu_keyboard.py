from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_main_menu_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🎁 Создать оффер", callback_data="menu:create_offer")
    builder.button(text="📋 Мои офферы", callback_data="menu:my_offers")
    builder.button(text="ℹ️ Как это работает", callback_data="menu:about")
    builder.button(text="🆘️ Поддержка", callback_data="menu:support")
    builder.adjust(1)
    return builder.as_markup()
