import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from routers.start import router as start_router
from routers.create_offer import router as create_offer_router


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(start_router)
    dp.include_router(create_offer_router)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())